import unittest
from datetime import date, timedelta

import test_settings
from fastapi.testclient import TestClient
from server.app import app, database


class StoreDiscoveryTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_views_use_a_seven_day_window_and_banner_clicks_are_separate(self):
        with database() as db:
            db.execute("DELETE FROM discovery_daily WHERE book_id='math6'")
            db.execute("INSERT INTO discovery_daily VALUES (?, 'view', 'math6', 80)",
                       ((date.today() - timedelta(days=8)).isoformat(),))
        for event in ('view', 'banner_click', 'view'):
            response = self.client.post('/api/discovery/events', json={'event': event, 'book_id': 'math6'})
            self.assertEqual(response.status_code, 204)
        data = self.client.get('/api/discovery').json()
        self.assertIn({'book_id': 'math6', 'value': 2}, data['trending'])
        self.assertNotEqual(self.client.get('/api/admin/discovery').status_code, 200)
        self.assertEqual(self.client.post('/api/discovery/events', json={'event': 'sale', 'book_id': 'math6'}).status_code, 422)

    def test_completed_orders_only_contribute_to_sellers(self):
        with database() as db:
            user = db.execute("INSERT INTO users(username,password,role) VALUES('rank_demo','unused','customer')").lastrowid
            for status, qty in [('completed', 2), ('pending', 4), ('cancelled', 6)]:
                db.execute("""INSERT INTO orders(id,order_number,user_id,customer_name,phone,address,total,status,created_at,updated_at)
                              VALUES(?,?,?,'demo','','',?,?,date('now'),date('now'))""",
                           (status, status, user, qty * 80000, status))
                db.execute("""INSERT INTO order_items(order_id,book_id,name,price,quantity,image)
                              VALUES(?, 'math6', 'demo', 80000, ?, '')""", (status, qty))
        rows = self.client.get('/api/discovery').json()['sellers']
        self.assertIn({'book_id': 'math6', 'value': 2}, rows)
        with database() as db:
            db.execute('DELETE FROM orders WHERE user_id=?', (user,))
            db.execute('DELETE FROM users WHERE id=?', (user,))
