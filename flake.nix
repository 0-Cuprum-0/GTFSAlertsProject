{
  description = "Dev env for micropython";

  inputs = {
    nixpkgs.url = "github:nixos/nixpkgs/nixos-26.05";
    micro-gui = {
      url = "github:peterhinch/micropython-micro-gui";
      flake = false;
    };
  };

  outputs = { self , nixpkgs, micro-gui,... }: let
    # system should match the system you are running on
    system = "x86_64-linux";

  in {
    devShells."${system}".default = let
      pkgs = import nixpkgs { inherit system; };
    in pkgs.mkShell {
      packages = with pkgs; [
      cowsay
      mpremote
      picocom
      lsof
          (python313.withPackages (ps: with ps; [
	      gtfs-realtime-bindings
	      requests
	      micropython
	      esptool
		adafruit-ampy
		twine
		#python-semantic-release
		wheel
		certifi# not directly required, pinned by Snyk to avoid a vulnerability
		cryptography# not directly required, pinned by Snyk to avoid a vulnerability
		pygments# not directly required, pinned by Snyk to avoid a vulnerability
		requests# not directly required, pinned by Snyk to avoid a vulnerability
		setuptools# not directly required, pinned by Snyk to avoid a vulnerability
		urllib3# not directly required, pinned by Snyk to avoid a vulnerability
		zipp# not directly required, pinned by Snyk to avoid a vulnerability
	
    ]))  


      ];
      MICRO_GUI_SRC = "${micro-gui}";

      shellHook = ''
      echo "Welcome  to dev enviroment for python + micropython "
      '';
    };
  };
}
