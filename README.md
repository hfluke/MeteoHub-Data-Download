This is a script to download all historical snow and wind data hosted by MeteoHub. MeteoHub is an open-data portal for Italian meteorological data. This README file details how to create an account for MeteoHub and how to use this script to download data.

### Required packages

To install required packages, run the following command.

```
pip install -r requirements.txt
```

### How to create a new MeteoHub account and save 

A new MeteoHub account can be created by going to the [MeteoHub Website](https://meteohub.agenziaitaliameteo.it/app/register) and filling in the required fields. Once this is done, create a new file called "credentials.json" in the same directory as this README file. Copy and paste the following text into this new file.
```
{
    "username": "myUsername@example.com",
    "password": "myPassword"
}
```
Replace "myUsername@example.com" with your MeteoHub username and myPassword with your password. This will allow the script to automatically generate new Bearer tokens. This information is not shared anywhere besides MeteoHub.

### How to use this script to download data

This script can download all historical snow or wind data. To run the program, run one of the following commands in the command line.

```
python main.py snow
python main.py wind
```

You can visit [MeteoHub's Requests Viewer](https://meteohub.agenziaitaliameteo.it/app/requests) for a visualization of the files that are preparing to download.
