class LowBalance(Exception):
    pass

Balance=1000
required=2000
try:
    if Balance<required:
        raise LowBalance("no sufficient funds")
except LowBalance as e:
    print("raised exception",e)
finally:
    print("transaction completed")