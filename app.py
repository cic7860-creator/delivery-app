import streamlit as st
import datetime
import requests 

st.set_page_config(page_title="새벽배송 출발 알리미", layout="centered")
st.title("🚚 새벽배송 출발 알리미")
st.write("기사님, 오늘도 안전 운전하세요!")
st.divider() 

vehicle_list = ["선택해주세요", "12가3456", "34나5678", "56다9012"]
selected_vehicle = st.selectbox("차량 번호", vehicle_list)

route_list = ["선택해주세요", "강북A노선", "강남B노선"]
selected_route = st.selectbox("배송 노선", route_list)
st.write("") 

def get_driving_time(start_lon, start_lat, end_lon, end_lat, api_key):
    url = "https://apis.openapi.sk.com/tmap/routes?version=1&format=json"
    headers = {
        "appKey": api_key,
        "Accept": "application/json"
    }
    payload = {
        "startX": str(start_lon), "startY": str(start_lat),
        "endX": str(end_lon), "endY": str(end_lat),
        "reqCoordType": "WGS84GEO", "resCoordType": "WGS84GEO",
        "searchOption": "0", "trafficInfo": "N"
    }
    try:
        response = requests.post(url, json=payload, headers=headers)
        result = response.json()
        
        # 👇 Tmap 서버가 거절한 '진짜 이유'를 화면에 출력하도록 추가했습니다.
        if 'error' in result:
            st.error(f"❌ Tmap 서버 거절 사유: {result['error']['message']}")
            return None
            
        total_time_sec = result['features'][0]['properties']['totalTime']
        return total_time_sec
    except Exception as e:
        st.error(f"❌ 시스템 통신 에러: {str(e)}")
        return None 

if st.button("🚀 센터 출발 확인", type="primary", use_container_width=True):
    if selected_vehicle == "선택해주세요" or selected_route == "선택해주세요":
        st.warning("⚠️ 차량 번호와 노선을 모두 선택해주세요!")
    else:
        current_time = datetime.datetime.now()
        st.success(f"✅ [{current_time.strftime('%H:%M:%S')}] {selected_vehicle} 차량 출발 등록 완료.")
        st.info("🔄 매장별 도착 예정 시간(ETA)을 계산합니다...")
        
        try:
            TMAP_KEY = st.secrets["tmap_api_key"]
        except:
            st.error("⚠️ Tmap API 키가 설정되지 않았습니다.")
            st.stop()
            
        center_lon, center_lat = 126.9780, 37.5665 
        stores = [
            {"name": "강남1호점", "lon": 127.0276, "lat": 37.4979},
            {"name": "강남2호점", "lon": 127.0396, "lat": 37.5015}
        ]
        
        unloading_time_per_store = datetime.timedelta(minutes=15) 
        
        st.write("### 📍 배송 예정 시간표")
        
        prev_lon, prev_lat = center_lon, center_lat
        estimated_arrival = current_time
        
        for store in stores:
            driving_time_sec = get_driving_time(prev_lon, prev_lat, store["lon"], store["lat"], TMAP_KEY)
            
            if driving_time_sec:
                estimated_arrival += datetime.timedelta(seconds=driving_time_sec)
                st.success(f"🏪 {store['name']} : 새벽 {estimated_arrival.strftime('%H시 %M분')} 경 도착 예정")
                
                estimated_arrival += unloading_time_per_store
                prev_lon, prev_lat = store["lon"], store["lat"]
            else:
                st.error(f"⚠️ {store['name']} 경로 계산 실패 (위의 빨간색 거절 사유를 확인해주세요)")