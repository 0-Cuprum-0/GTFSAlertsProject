# GTFSFetcher
A Python + Micropython project for esp32(with ssd1306 display , wifi, bt etc) that uses gtfs data about transport alerts and displays affected public transport units(busses/metro/trams etc). 

## Structure

On my laptop there are 2 systemd services:gtfs_fetcher- fetches and parses data, gtfs_server - sends this data. server is on all the time and it broadcasts the timestamp of the last fetched data over UDP protocol to all devices on the network. Client(esp32) listens to this all the time, and compares received timestamp to the one in its file, when they are different - sends a request to the laptop to get the data. 

Gui library used - [micropython-micro-gui](https://github.com/peterhinch/micropython-micro-gui/tree/main)

## Programs used:
`mpremote`
the most used commands:
```
mpremote fs cp -r . :
mpremote run fetch.py 

```
`esptools` - only once for flashing


## Systemd services and timers (in etc/nixos/configuration.nix)

```

systemd.timers.gtfs_fetcher = {
  wantedBy = [ "timers.target" ];
    timerConfig = {
      OnBootSec = "5m";
      OnUnitActiveSec = "6h";
      Persistent = true;
      Unit = "gtfs_fetcher.service";
    };
};

systemd.services.gtfs_fetcher = {
  script = ''
    cd /home/cuprum/GTFSAlertsProject/server/
    ${pkgs.python313.withPackages (python-pkgs: [
	python-pkgs.gtfs-realtime-bindings
	python-pkgs.requests

		
    ])



    }/bin/python ./parser.py
    ${pkgs.coreutils}/bin/python ./parser.py
  '';
  serviceConfig = {
    Type = "oneshot";  
    User = "cuprum";
  };
};

systemd.services.gtfs_server= {
  description = "Server responsible for sending gtfs data to esp32 project ";
  serviceConfig = {
    User = "cuprum";
    Restart = "always";
  };
  script = ''

  ${pkgs.python313}/bin/python   /home/cuprum/GTFSAlertsProject/server/server_handler.py
  '';
  wantedBy = [ "multi-user.target" ]; # starts after login
};




```


