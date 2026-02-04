import subprocess
import json

def check_status():
    try :
        with open ('inventory.json','r') as f:
                    config = json.load(f)
        server = config["server_1"]
        print(server)
        check_space = subprocess.run(['df','-h'],capture_output=True,text=True)
        report = {
               "server_name":server,
               "disk_status" : check_space.split('\n')[1],
                "status" : "Healthy"
        }

        with open("health_report.json",'w') as out :
               json.dump(report,out,indent=4)

               print("success: report save in health_report.json")
    
    except FileNotFoundError :
           print("inventory.json file not found ")
    except Exception as a :
           print (f"something was heppen :{a}")

check_status()