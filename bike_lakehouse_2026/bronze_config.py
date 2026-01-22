BASE_PATH = "/Volumes/workspace/bronze/source_system"
INGESTION_DATA = [
    {
        "source": "crm",
        "path": f"{BASE_PATH}/source_crm-20260120T164731Z-3-001/source_crm/cust_info.csv",
        "table": "crm_cust_info"
    },
    {
        "source": "crm",
        "path": f"{BASE_PATH}/source_crm-20260120T164731Z-3-001/source_crm/prd_info.csv",
        "table": "crm_prd_info"
    },
    {
        "source": "crm",
        "path": f"{BASE_PATH}/source_crm-20260120T164731Z-3-001/source_crm/sales_details.csv",
        "table": "crm_sales_details"
    }
]