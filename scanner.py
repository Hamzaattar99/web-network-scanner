import socket
from concurrent.futures import ThreadPoolExecutor

MAX_THREADS = 200


def scan_port(target, port, results):
    
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        sock.connect((target,port))
    except:
        results[port] = (False, None)
    else:
        try:
            service = socket.getservbyport(port)
        except:
            service = None
            
        results[port] = (True, service)
    finally:
        sock.close()
        
        
def scan_ports(target, start_port=1, end_port=1024):
    
    results = {}
    
    def worker(port):
        scan_port(target, port, results)
    
    with ThreadPoolExecutor(max_workers= MAX_THREADS) as executor:
        
        for port in range(start_port, end_port + 1):
            executor.submit(worker, port)
            

    return results





if __name__ == "__main__":
    target = "127.0.0.1"
    res = scan_ports(target)
    
    for port, (status, service) in  res.items():
        line = f"Port {port} -> {'Open' if status else 'Closed'} "
        
        if service:
            line += f"({service})"
        
        print(line)