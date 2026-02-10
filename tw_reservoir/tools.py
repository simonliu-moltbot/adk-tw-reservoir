import requests
from typing import List, Dict, Any, Optional

API_URL = "https://www.taiwanstat.com/waters/latest"

def fetch_data() -> Dict[str, Any]:
    """Fetches raw data from the API."""
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        data = response.json()
        # The API returns a list containing a single dictionary: [{"Name": {...}, ...}]
        if isinstance(data, list) and len(data) > 0:
            return data[0]
        return {}
    except Exception as e:
        print(f"Error fetching data: {e}")
        return {}

def list_reservoirs() -> str:
    """
    List all major reservoirs and their current capacity percentage.
    Returns a formatted string summary.
    """
    data = fetch_data()
    if not data:
        return "無法取得水庫資料 (Failed to fetch reservoir data)."
    
    lines = []
    # Sort by percentage descending
    # item is (name, dict)
    sorted_items = sorted(data.items(), key=lambda x: float(x[1].get('percentage', 0)), reverse=True)
    
    for name, info in sorted_items:
        percentage = info.get('percentage', 0)
        update_at = info.get('updateAt', 'Unknown')
        lines.append(f"{name}: {percentage}% (更新: {update_at})")
        
    return "\n".join(lines)

def get_reservoir_detail(name: str) -> str:
    """
    Get detailed information for a specific reservoir.
    Args:
        name: The name of the reservoir (e.g., '石門', '翡翠'). Fuzzy match supported.
    """
    data = fetch_data()
    if not data:
        return "無法取得水庫資料。"
        
    # Fuzzy match
    matched_key = None
    for key in data.keys():
        if name in key:
            matched_key = key
            break
            
    if not matched_key:
        return f"找不到名稱包含 '{name}' 的水庫。"
        
    info = data[matched_key]
    # Keys: baseAvailable, id, updateAt, volumn, percentage, daliyOverflow, daliyInflow, daliyNetflow, name
    
    return (
        f"【{info.get('name')}】\n"
        f"💧 目前蓄水量: {info.get('volumn')} 萬立方公尺\n"
        f"📊 蓄水百分比: {info.get('percentage')}%\n"
        f"📉 有效容量: {info.get('baseAvailable')} 萬立方公尺\n"
        f"🔄 進水量: {info.get('daliyInflow')} 萬立方公尺\n"
        f"📤 出水量: {info.get('daliyOverflow')} 萬立方公尺\n"
        f"🕒 更新時間: {info.get('updateAt')}"
    )

def get_critical_reservoirs(threshold: float = 30.0) -> str:
    """
    List reservoirs where the water level is below a specific threshold (default 30%).
    Args:
        threshold: The percentage threshold (0-100).
    """
    data = fetch_data()
    if not data:
        return "無法取得水庫資料。"
        
    critical_list = []
    for name, info in data.items():
        try:
            p = float(info.get('percentage', 100))
            if p < threshold:
                critical_list.append(f"{name} ({p}%)")
        except:
            continue
            
    if not critical_list:
        return f"目前沒有水庫低於 {threshold}% 的蓄水量。"
        
    return f"⚠️ 蓄水量低於 {threshold}% 的水庫：\n" + "\n".join(critical_list)
