import requests
import ping3
import speedtest

def get_ip():
    try:
        res = requests.get("https://ipinfo.io/json").json() #url mostra meu ip publico
        return {
            "ip": res.get("ip"),
            "cidade": res.get("city"),
            "regiao": res.get("region"),
            "pais": res.get("country"),
            "org": res.get("org")  # provedor
        }
    except Exception as e:
        print(e)
    return None
    
    
def get_ping(host="8.8.8.8"):
    try:
        delay = ping3.ping(host, timeout=2)
        return round(delay * 1000, 2) if delay is not None else -1
    except Exception as e:
        print(e)
        return -1
    
    
def is_online():
    try:
        requests.get("https://www.google.com", timeout=3)
        return True
    except:
        return False
    

def get_speed():
    try:
        st = speedtest.Speedtest(secure=True)
        st.get_best_server()
        download = st.download() / 1_000_000 #Mbps
        upload = st.upload() / 1_000_000
        return {
            "download" : round(download, 2),
            "upload": round(upload, 2)
        }
    except Exception as e:
        print("Erro Speed:", e)
        return None
        
    
def get_all_status():
    return {
        "ping": get_ping(),
        "online": is_online(),
        "ip_info": get_ip(),
    }
