import sqlite3
import pandas as pd
import logging
from ingestion_db import ingest_db


logging.basicConfig(
filename="logs/get_vendor_summary.log",
level=logging.DEBUG,
format="%(asctime)s-%(levelname)s-%(message)s",
filemode="a"
)

def create_vendor_summary(conn):
    """This function will merge the different tables to get the overall vendor summary and adding new columns to resultant data """
    vendor_sales_summary=pd.read_sql_query("""
    with Freight_summary as 
    (select vendorNumber, sum(Freight) as FreightCost 
    from vendor_invoice group by vendorNumber),

    PurchaseSummary as
    (select 
    p.VendorNumber,
    p.VendorName,
    p.Brand,
    p.description,
    p.PurchasePrice,
    pp.volume,
    pp.Price as ActualPrice,
    Sum(p.Quantity) TotalPurchaseQuantity,
    sum(p.Dollars) as TotalPurchaseDollars
    From purchases p
    join purchase_prices pp
    on p.Brand=pp.Brand
    where p.PurchasePrice>0
    group by p.VendorNumber,p.VendorName,p.Brand,p.description,p.PurchasePrice,pp.Price,pp.volume),

    SalesSummary as
    (select 
    vendorNO,
    Brand,
    SUM(SalesDollars) as TotalSalesDollars,
    SUM(SalesPrice) as TotalSalesPrice,
    SUM(SalesQuantity) as TotalSalesQuantity,
    SUM(ExciseTax) as TotalExciseTax
    From sales
    group by vendorNO,Brand)

    SELECT
    ps.VendorNumber,
    ps.VendorName,
    ps.Brand,
    ps.description,
    ps.ActualPrice,
    ps.PurchasePrice,
    ps.volume,
    ps.TotalPurchaseQuantity,
    ps.TotalPurchaseDollars,
    ss.TotalSalesDollars,
    ss.TotalSalesPrice,
    ss.TotalSalesQuantity,
    fs.FreightCost,
    ss.TotalExciseTax
    FROM
    PurchaseSummary ps
    left join SalesSummary ss
    on ps.VendorNumber=ss.vendorNO and ps.brand=ss.brand
    left join Freight_summary fs
    on ps.vendorNumber=fs.vendorNumber
    order by ps.VendorNumber,ps.Brand,ps.TotalPurchaseDollars desc
    """,conn)
    return vendor_sales_summary

def clean_data(df):
    """This function will clean the data """
    # Changing datatype to float
    df['volume'] = df['volume'].astype('float')
    
    # Filling missing value with 0
    df.fillna(0,inplace=True)
    
    # Removing spaces from categorical column
    df['VendorName']=df['VendorName'].str.strip()
    df['description']=df['description'].str.strip()
    
    # Creating new column for better analysis
    vendor_sales_summary['GrossProfit'] = vendor_sales_summary['TotalSalesDollars']-vendor_sales_summary['TotalPurchaseDollars']
    vendor_sales_summary['ProfitMargin']=(vendor_sales_summary['GrossProfit'] / vendor_sales_summary['TotalSalesDollars']) * 100
    vendor_sales_summary['StockTurnover'] = vendor_sales_summary['TotalSalesQuantity'] / vendor_sales_summary['TotalPurchaseQuantity']
    vendor_sales_summary['SalestoPurchaseRatio']=vendor_sales_summary['TotalSalesDollars']/vendor_sales_summary['TotalPurchaseDollars']
    
    return df
    
    
if __name__=='__main__':
    # Creating database connection
    conn= sqlite3.connect('inventory.db')
    
    logging.info('Creating Vendor Summary Table....')
    summary_df=create_vendor_summary(conn)
    logging.info(summary_df.head())
    
    logging.info('Cleaning Data...')
    clean_df = clean_data(summary_df)
    logging.info(clean_df.head())
    
    logging.info('Ingesting Data...')
    ingest_db(clean_df,'vendor_sales_summary',conn)
    logging.info('Completed')
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    