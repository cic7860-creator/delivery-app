import streamlit as st
import datetime

# 1. 페이지 기본 설정 (모바일에서 보기 좋게 중앙 정렬)
st.set_page_config(page_title="새벽배송 출발 알리미", layout="centered")

# 2. 상단 타이틀
st.title("🚚 새벽배송 출발 알리미")
st.write("기사님, 오늘도 안전 운전하세요!")

st.divider() # 시각적으로 분리하는 가로선

# 3. 차량 번호 및 노선 선택 (기사님들이 직접 입력하지 않고 선택하도록 구성)
# 현장 피드백을 반영하여 'ID' 대신 '차량 번호'를 사용합니다.
vehicle_list = ["선택해주세요", "12가3456", "34나5678", "56다9012"]
selected_vehicle = st.selectbox("차량 번호", vehicle_list)

route_list = ["선택해주세요", "강북A노선", "강남B노선", "경기남부C노선"]
selected_route = st.selectbox("배송 노선", route_list)

st.write("") # 버튼 위 약간의 여백 생성

# 4. 출발 버튼 만들기
# use_container_width=True 옵션을 주면 모바일 화면 가로폭을 꽉 채우는 큰 버튼이 됩니다.
if st.button("🚀 센터 출발 확인", type="primary", use_container_width=True):
    
    # 예외 처리: 차량번호나 노선을 선택하지 않고 누른 경우
    if selected_vehicle == "선택해주세요" or selected_route == "선택해주세요":
        st.warning("⚠️ 차량 번호와 노선을 모두 선택해주세요!")
        
    # 정상적으로 선택하고 누른 경우
    else:
        # 현재 출발 시간 기록
        now = datetime.datetime.now().strftime("%H:%M:%S")
        
        # 기사님께 보여줄 성공 메시지
        st.success(f"✅ [{now}] {selected_vehicle} 차량, {selected_route} 출발이 정상적으로 등록되었습니다.")
        
        # 추후 백엔드에서 돌아갈 로직을 위한 임시 안내 문구
        st.info("🔄 점주님들께 도착 예정 시간 계산 및 알림톡 전송을 시작합니다...")
        
        # --- 기존 코드 이어서 ---
        # 기사님께 보여줄 성공 메시지
        st.success(f"✅ [{now}] {selected_vehicle} 차량, {selected_route} 출발이 정상적으로 등록되었습니다.")
        
        # 추후 백엔드에서 돌아갈 로직을 위한 임시 안내 문구
        st.info("🔄 매장별 도착 예정 시간(ETA)을 계산합니다...")
        
        # ---------------------------------------------------------
        # [추가되는 로직] 노선별 가맹점 목록 및 예상 도착 시간 계산
        # ---------------------------------------------------------
        
        # 1. 선택한 노선에 따른 배송 가맹점 리스트 (추후 엑셀이나 DB에서 불러오게 됩니다)
        if selected_route == "강북A노선":
            stores = ["강북1호점", "강북2호점", "강북3호점"]
        elif selected_route == "강남B노선":
            stores = ["강남1호점", "강남2호점"]
        else:
            stores = ["테스트가맹점A", "테스트가맹점B", "테스트가맹점C"]
            
        # 2. 도착 예정 시간 계산 시뮬레이션 (Tmap API 연동 위치)
        # 실제로는 Tmap API에 '센터 좌표'와 '각 매장의 위도/경도 좌표'를 보내서 소요 시간을 받아옵니다.
        
        import datetime
        current_time = datetime.datetime.now()
        unloading_time_per_store = datetime.timedelta(minutes=15) # 매장당 하차 및 검수 시간 (15분)
        
        st.write("### 📍 배송 예정 시간표")
        
        for i, store in enumerate(stores):
            # API 연동 전 임시 가설: 매장 간 이동 시간이 25분씩 걸린다고 가정
            driving_time = datetime.timedelta(minutes=25 * (i + 1))
            
            # 이전 매장들에서 소요된 하차 작업 시간 누적 계산
            accumulated_work_time = unloading_time_per_store * i
            
            # 최종 도착 예정 시간 = 현재 출발 시간 + 운전 시간 + 앞선 매장들의 작업 시간
            eta = current_time + driving_time + accumulated_work_time
            
            # 화면에 결과 출력 (이 데이터를 나중에 알림톡으로 쏘게 됩니다)
            st.success(f"🏪 {store} : 새벽 {eta.strftime('%H시 %M분')} 경 도착 예정")

        st.info("💬 위 시간에 맞춰 각 점주님들께 알림톡이 발송될 예정입니다.")