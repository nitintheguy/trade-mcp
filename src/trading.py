import logging
from kiteconnect import KiteConnect

class Trader:
    def __init__(self, kite: KiteConnect):
        self.kite = kite
    
    def place_order(self, symbol, exchange, quantity, order_type="MARKET", product="CNC"):
        try:
            order_id = self.kite.place_order(
                tradingsymbol=symbol,
                exchange=exchange,
                transaction_type=self.kite.TRANSACTION_TYPE_BUY,
                quantity=quantity,
                variety=self.kite.VARIETY_REGULAR,
                order_type=getattr(self.kite, f"ORDER_TYPE_{order_type}"),
                product=getattr(self.kite, f"PRODUCT_{product}"),
                validity=self.kite.VALIDITY_DAY
            )
            logging.info(f"Order placed successfully. ID: {order_id}")
            return order_id
        except Exception as e:
            logging.error(f"Order placement failed: {e}")
            return None
    
    def get_orders(self):
        return self.kite.orders()
    
    def get_instruments(self, exchange="NSE"):
        return self.kite.instruments(exchange)