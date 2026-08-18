
import psutil
import sys
import os
import time
import schedule

def Processscan():
    listprocess = []

    for proc in psutil.process_iter():
        info = proc.as_dict(attrs = ["pid","name","username","status"])
        info["cpu_percent"] = proc.cpu_percent(None)
        info["memory_percent"] = proc.memory_percent()

        listprocess.append(info)

    return listprocess
        
def platformsurvillance(foldername):
    Border = "-"*50
    Ret = False

    Ret = os.path.exists(foldername)
    if (Ret == True):
        Ret = os.path.isdir(foldername)
        if(Ret == False):
            print("unable to proced as directory name is existing but its not a directory")
    else:
        os.mkdir(foldername)
        print("directory for the logfile get created successfully")

    timestamp = time.strftime("%Y-%m-%d_%H-%S")

    filename = os.path.join(foldername,"Marvellous_%s.log"%timestamp)

    fobj = open(filename,"w")

    print("log file get successfully created with name {filename}")

    fobj.write(Border+"\n")
    fobj.write("--------Marvellous platform survillence system---------")
    fobj.write("log file get created at:"+timestamp+"\n")
    fobj.write(Border+"\n\n")

    fobj.write("-----------------system report-----------------")

    #cpu information
    fobj.write("number of active cpu core : %s\n" %psutil.cpu_count())
    fobj.write("cpu usage : %s %%\n" %psutil.cpu_percent())
    fobj.write(Border+"\n")

    #RAM information
    memory = psutil.virtual_memory()
    fobj.write("RAM usage : %s %%\n" %memory.percent)
    fobj.write("Total RAM available : %s\n" %memory.total)
    fobj.write(Border+"\n\n")

    #network usage
    netobj = psutil.net_io_counters()

    fobj.write("network usage report \n")
    fobj.write("sent : %.2f MB\n"%(netobj.bytes_sent / (1024 * 1024)))
    fobj.write("Recive : %.2f MB\n"%(netobj.bytes_recv / (1024 * 1024)))

    #process log
    data = Processscan()
    for info in data:
        #fobj.write(f"{info}\n")
        fobj.write("PID :%s\n" %info.get("pid"))
        fobj.write("Name :%s\n" %info.get("name"))
        fobj.write("username :%s\n" %info.get("username"))
        fobj.write("status :%s\n" %info.get("status"))
        fobj.write("cpu usage :%.2f\n" %info.get("cpu_percent"))
        fobj.write("RAM usage :%.2f\n" %info.get("memory_percent"))


        fobj.write(Border+"\n")
    
    fobj.write(Border+"\n")
    fobj.write("--------------------------end of log file-----------------------")
    fobj.write(Border+"\n")

    fobj.close()


def main():
    

    Border = "-"*50
    print(Border)
    print("--------Marvellous platform survillence system---------")
    print(Border)

    if(len(sys.argv)==2):
        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("this automation script is used to perform")
            print("1: it fetch the information of running process")
            print("2: it fetch the information about the primary storage as RAM")
            print("3: it fetch the information about the secondary storage as HDD")
            print("4: it fetch the information about the microprocessor")
            print("5 : it get auto schedule periodically")
            print("6: it maintain all the record into log file")
            print("7: it senf the log file through mail periodically")
            
        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print("use the automation script as :")
            print(f"python {sys.argv[0]} time_intervall folder_name")
            print("time_intervall : time in minute for periodic execution")
            print("folder_name : name of the folder for log file creation")
        else:
            print("invalid number of arguments :")
            print("unable to proced as argument are not matching")
            
    elif(len(sys.argv)==3):

       # print("cpu usage :",psutil.cpu_percent())
        print("schedular start successfully")
        print("press ctrl + c to abort the automation scripts ")
        schedule.every(int(sys.argv[1])).minute.do(platformsurvillance,sys.argv[2])

        while True:
            schedule.run_pending()
            time.sleep(1)

    else:
        print("Invallid number of arguments")
        print("unable to proceed as argument are not matching")
        print("please use --h or --u flag for getting more details")


    print(Border)
    print("Thank you for using our automation system")
    print(Border)

if __name__ == "__main__":
    main()