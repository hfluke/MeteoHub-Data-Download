import os
import threading
import src.MeteoHubUtil as MeteoHubUtil


dates = [
    {"yearOffset": 0, "month": 1,  "day": 1},
    {"yearOffset": 0, "month": 1,  "day": 15},
    {"yearOffset": 0, "month": 2,  "day": 1},
    {"yearOffset": 0, "month": 2,  "day": 15},
    {"yearOffset": 0, "month": 3,  "day": 1},
    {"yearOffset": 0, "month": 3,  "day": 15},
    {"yearOffset": 0, "month": 4,  "day": 1},
    {"yearOffset": 0, "month": 4,  "day": 15},
    {"yearOffset": 0, "month": 5,  "day": 1},
    {"yearOffset": 0, "month": 5,  "day": 15},
    {"yearOffset": 0, "month": 6,  "day": 1},
    {"yearOffset": 0, "month": 6,  "day": 15},
    {"yearOffset": 0, "month": 7,  "day": 1},
    {"yearOffset": 0, "month": 7,  "day": 15},
    {"yearOffset": 0, "month": 8,  "day": 1},
    {"yearOffset": 0, "month": 8,  "day": 15},
    {"yearOffset": 0, "month": 9,  "day": 1},
    {"yearOffset": 0, "month": 9,  "day": 15},
    {"yearOffset": 0, "month": 10, "day": 1},
    {"yearOffset": 0, "month": 10, "day": 15},
    {"yearOffset": 0, "month": 11, "day": 1},
    {"yearOffset": 0, "month": 11, "day": 15},
    {"yearOffset": 0, "month": 12, "day": 1},
    {"yearOffset": 0, "month": 12, "day": 15},
    {"yearOffset": 1, "month": 1,  "day": 1},
]


def main(parameter):

    if not os.path.exists(f"data"):
        os.makedirs(f"data")
    if not os.path.exists(f"data/{parameter}"):
        os.makedirs(f"data/{parameter}")

    token = MeteoHubUtil.loadToken()

    stopEvent = threading.Event()

    t1 = threading.Thread(target=makeDataRequests, args=(token, parameter, stopEvent))
    t2 = threading.Thread(target=downloadData, args=(token, parameter, stopEvent))

    t1.start()
    t2.start()

    t1.join()
    t2.join()


def makeDataRequests(token, parameter, stopEvent):

    datasets = MeteoHubUtil.listDatasets(token)
    for d in datasets:
        if d["category"] != "OBS":
            continue

        datasetName = d["id"]
        if datasetName in MeteoHubUtil.getMostRecentDataset(parameter):
            continue 

        for year in range(1990, 2027):
            for i in range(len(dates)-1):

                while (MeteoHubUtil.getNumRemainingRequests(token) <= 0 
                       or MeteoHubUtil.getStorageUsed(token) > 800000000): # 800 MB
                    MeteoHubUtil.rest() # do not make requests when requests staging is full
                
                startDate = MeteoHubUtil.formatDate(year, dates[i])
                endDate = MeteoHubUtil.formatDate(year, dates[i+1])

                MeteoHubUtil.requestData(token, parameter, datasetName, startDate, endDate)
                MeteoHubUtil.rest() # rest between requests
    
    while len(MeteoHubUtil.listRequests(token)) > 0:
        MeteoHubUtil.rest() # don't exit program until all files have been downloaded
    
    stopEvent.set()


def downloadData(token, parameter, stopEvent):
    while not stopEvent.is_set():
        requestsList = MeteoHubUtil.listRequests(token)
        for r in requestsList:
            if r["status"] == "PENDING":
                continue

            datasetName, date = r["name"].split("_")
            if r["status"] == "SUCCESS":
                MeteoHubUtil.downloadData(token, parameter, r["fileoutput"], datasetName, date)
            elif r["status"] == "FAILURE":
                MeteoHubUtil.reportError("downloadData", "FAILURE", r["error_message"], datasetName, date)

            MeteoHubUtil.deleteData(token, r["id"])
            MeteoHubUtil.rest()
