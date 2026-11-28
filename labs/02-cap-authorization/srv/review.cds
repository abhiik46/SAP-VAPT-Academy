// SPDX-License-Identifier: MIT
using { academy as db } from '../db/schema';
@requires: 'authenticated-user'
service ReviewService {
  @readonly
  @restrict: [{ grant: 'READ', to: ['Reader', 'Reviewer'] }]
  entity Orders as projection on db.Orders;
  @readonly
  @restrict: [{ grant: 'READ', to: 'Reviewer' }]
  entity ReviewQueue as projection on db.Orders;
}
