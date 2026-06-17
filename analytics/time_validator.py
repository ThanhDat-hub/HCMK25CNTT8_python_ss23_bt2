from datetime import datetime

def parse_and_inspect_date(date_str: str):
   
    try:
        parsed_date = datetime.strptime(date_str, "%Y-%m-%d")
        return parsed_date, True, None

    except ValueError:
        warning = f"Định dạng ngày không hợp lệ: '{date_str}'"
        return None, False, warning