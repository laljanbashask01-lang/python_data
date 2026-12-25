import logging

logging.basicConfig(
    filename='basha.txt',
    filemode='a',
    format='%(asctime)s %(levelname)s %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

for i in range(0, 15):
    if i % 2 == 0:
        logging.warning('logging warning')
    elif i % 3 == 0:
        logging.critical('logging error')
    else:
        logging.error('logging confusion')

try:
    j=10/0
except:
    logging.error('division by zero')
print('basha')