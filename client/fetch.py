from connect_funcs import connect_wifi, fetch_data , log_screen, udp_receive,  are_equal, write_file

import wifi_data


try:
    connect_wifi()
except Exception as e :
    print(str(e))
finally:
    log_screen("Connected to wifi")



#
#if connect_wifi():
#    log_screen("Connected to wifi")
#else:
#    print("didnt work")
#    

while True:
    received_msg, addr = udp_receive()
    if are_equal(received_msg) == False:
        try:
            print("Starting to fetch data")
            resp = fetch_data("http://" + addr + ":8000/data")
            print("Fetched data sucssessfully")
            write_file(resp)

        except Exception as e:
             print( str(e))


    else:
        continue
