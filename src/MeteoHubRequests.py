import requests


def tokenStatus(token):
    return requests.get(
        url="https://meteohub.agenziaitaliameteo.it/auth/status",
        headers={"Authorization": f"Bearer {token}"}
    )


def generateToken(credentials):
    return requests.post(
        url="https://meteohub.agenziaitaliameteo.it/auth/login",
        data={
            "username": f"{credentials["username"]}",
            "password": f"{credentials["password"]}"
        }
    )


def listDatasets(token):
    return requests.get(
        url="https://meteohub.agenziaitaliameteo.it/api/datasets",
        headers={"Authorization": f"Bearer {token}"}
    )
    

def getNumRemainingRequests(token):
    return requests.get(
        url="https://meteohub.agenziaitaliameteo.it/api/hourly",
        headers={"Authorization": f"Bearer {token}"}
    )


def getStorageUsed(token):
    return requests.get(
        url="https://meteohub.agenziaitaliameteo.it/api/usage",
        headers={"Authorization": f"Bearer {token}"}
    )


def requestData(token, parameter, datasetName, startDate, endDate):
    if parameter == "snow":
        return requestSnowData(token, datasetName, startDate, endDate)
    elif parameter == "wind":
        return requestWindData(token, datasetName, startDate, endDate)
    else:
        raise RuntimeError


def requestSnowData(token, datasetName, startDate, endDate):
    return requests.post(
        url="https://meteohub.agenziaitaliameteo.it/api/data",
        json={
            "filters": {
                "level": [{
                    "code": "1,0,0,0",
                    "desc": "Ground or water surface",
                    "active": True
                }],
                "product": [{
                    "code": "B13013",
                    "desc": "TOTAL SNOW DEPTH",
                    "active": True
                }],
                "timerange": [{
                    "code": "254,0,0",
                    "desc": "Analysis or observation, istantaneous value",
                    "active": True
                }]
            },
            "reftime": {
                "from": startDate,
                "to": endDate
            },
            "only_reliable": False,
            "output_format": "json",
            "dataset_names": [
                datasetName
            ],
            "request_name": f"{datasetName}_{startDate}"
        },
        headers={"Authorization": f"Bearer {token}"}
    )


def requestWindData(token, datasetName, startDate, endDate):
    return requests.post(
        url="https://meteohub.agenziaitaliameteo.it/api/data",
        json={
            "filters": {
                "level": [{
                    "code": "103,10000,0,0",
                    "desc": "10.000m above ground",
                    "active": True
                }],
                "product": [{
                    "code": "B11002",
                    "desc": "WIND SPEED",
                    "active": True
                }],
                "timerange": [{
                    "code": "254,0,0",
                    "desc": "Analysis or observation, istantaneous value",
                    "active": True
                }]
            },
            "reftime": {
                "from": startDate,
                "to": endDate
            },
            "only_reliable": False,
            "output_format": "json",
            "dataset_names": [
                datasetName
            ],
            "request_name": f"{datasetName}_{startDate}"
        },
        headers={"Authorization": f"Bearer {token}"}
    )


def listRequests(token):
    return requests.get(
        url="https://meteohub.agenziaitaliameteo.it/api/requests",
        headers={"Authorization": f"Bearer {token}"}
    )


def downloadData(token, filename):
    return requests.get(
        url=f"https://meteohub.agenziaitaliameteo.it/api/data/{filename}",
        headers={"Authorization": f"Bearer {token}"}
    )


def deleteRequest(token, requestId):
    return requests.delete(
        url=f"https://meteohub.agenziaitaliameteo.it/api/requests/{requestId}",
        headers={"Authorization": f"Bearer {token}"}
    )
