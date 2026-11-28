# SPDX-License-Identifier: MIT
"""Synthetic purchase-order authorization model; not SAP software."""
from dataclasses import dataclass
import unittest

@dataclass(frozen=True)
class User:
    name: str
    role: str
    org: str

@dataclass(frozen=True)
class Order:
    owner: str
    org: str
    approved: bool = False


def allowed(user, action, order):
    if user is None or user.org != order.org:
        return False
    if user.role == 'buyer':
        return action == 'read' and user.name == order.owner
    if user.role == 'manager':
        return (action == 'read' or
                (action == 'approve' and user.name != order.owner and not order.approved))
    if user.role == 'auditor':
        return action == 'read' and order.approved
    return False


class AuthorizationTests(unittest.TestCase):
    def setUp(self):
        self.order = Order('alice', 'A')
        self.buyer = User('alice', 'buyer', 'A')
        self.manager = User('mira', 'manager', 'A')
        self.auditor = User('sam', 'auditor', 'A')

    def test_own_read(self):
        self.assertTrue(allowed(self.buyer, 'read', self.order))

    def test_other_buyer_denied(self):
        self.assertFalse(allowed(User('bob', 'buyer', 'A'), 'read', self.order))

    def test_buyer_approval_denied(self):
        self.assertFalse(allowed(self.buyer, 'approve', self.order))

    def test_manager_approval(self):
        self.assertTrue(allowed(self.manager, 'approve', self.order))

    def test_self_approval_denied(self):
        self.assertFalse(allowed(User('alice', 'manager', 'A'), 'approve', self.order))

    def test_cross_org_denied(self):
        self.assertFalse(allowed(User('mira', 'manager', 'B'), 'read', self.order))

    def test_auditor_reads_approved_only(self):
        self.assertFalse(allowed(self.auditor, 'read', self.order))
        self.assertTrue(allowed(self.auditor, 'read', Order('alice', 'A', True)))

    def test_auditor_write_denied(self):
        self.assertFalse(allowed(self.auditor, 'approve', self.order))

    def test_anonymous_denied(self):
        self.assertFalse(allowed(None, 'read', self.order))

    def test_unknown_action_denied(self):
        self.assertFalse(allowed(self.manager, 'delete', self.order))

    def test_repeat_approval_denied(self):
        self.assertFalse(allowed(self.manager, 'approve', Order('alice', 'A', True)))


if __name__ == '__main__':
    unittest.main(verbosity=2)
