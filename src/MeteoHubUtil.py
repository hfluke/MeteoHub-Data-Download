import os
import json
from time import sleep
import src.MeteoHubRequests as MeteoHubRequests


def loadToken():
    dir = os.listdir()
    
    if ".token" in dir:
        with open(".token", "r") as f:
            token = f.readline()

        if MeteoHubRequests.tokenStatus == 200:
            return token
    
    if "credentials.json" in dir:
        with open("credentials.json", "r") as f:
            credentials = json.load(f)
        r = MeteoHubRequests.generateToken(credentials)

        if r.status_code == 200:
            with open(".token", "w") as f:
                f.write(r.json())
            return r.json()
                    
    raise RuntimeError


def listDatasets(token):
    datasets = MeteoHubRequests.listDatasets(token)
    if datasets.status_code == 200:
        return datasets.json()
    else:
        return False


def getMostRecentDataset(parameter):
    return os.listdir(f"data/{parameter}/")


def getNumRemainingRequests(token):
    repsonse = MeteoHubRequests.getNumRemainingRequests(token)
    if repsonse.status_code == 200:
        return repsonse.json()["remaining"]
    else:
        return 0
    

def getStorageUsed(token):
    repsonse = MeteoHubRequests.getStorageUsed(token)
    if repsonse.status_code == 200:
        return repsonse.json()["used"]
    else:
        return 0


def formatDate(year, date):
    return f"{year+date["yearOffset"]}-{date["month"]:02}-{date["day"]:02}T00:00:00.000000Z"


def requestData(token, parameter, datasetName, startDate, endDate):
    data = MeteoHubRequests.requestData(token, parameter, datasetName, startDate, endDate)
    if data.status_code == 202:
        return True
    else:
        reportError("request_data", data.status_code, data.content, datasetName, startDate)
        return False


def listRequests(token):
    requestsList = MeteoHubRequests.listRequests(token)
    if requestsList.status_code == 200:
        return requestsList.json()
    else:
        return False


def downloadData(token, parameter, filename, datasetName, date):
    if not parameter in ["snow", "wind"]:
        raise RuntimeError
    
    data = MeteoHubRequests.downloadData(token, filename)
    if data.status_code == 200:
        if not os.path.exists(f"data/{parameter}/{datasetName}"):
            os.makedirs(f"data/{parameter}/{datasetName}")
        newFilename = f"data/{parameter}/{datasetName}/IT_{datasetName}_{date[:10]}.json"
        with open(newFilename, "wb") as f:
            f.write(data.content)
        return True
    else:
        return False
    

def deleteData(token, requestId):
    d = MeteoHubRequests.deleteRequest(token, requestId)
    if d.status_code == 200:
        return True
    else:
        return False
    

def reportError(method, status, message="na", network="na", date="na"):
    with open("errors.txt", "a") as file:
        file.write(f"{method},{status},{message},{network},{date}\n")


def rest():
    sleep(5)
