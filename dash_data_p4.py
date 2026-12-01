"""Dashboard data for Phase 4 products (Cargo, Fleet, Works, Talent), rendered by previews.js.
All names are fictional, amounts are neutral USD, no region-specific places. Illustrative sample data only.
Merged into DASH by build_site.py (see DASH4)."""
from dash_data import det, kpi, cnt


def R(i, title, detail, **cols):
    return dict(id=i, title=title, detail=detail, **cols)


def tab(i, label, *rows):
    return {'id': i, 'label': label, 'rows': [list(r) if isinstance(r, (list, tuple)) else [r] for r in rows]}


def table(i, title, sub, columns, filters, flow, flabel, advlabel, rows, **extra):
    d = {'id': i, 'type': 'table', 'title': title, 'sub': sub, 'columns': columns, 'filters': filters,
         'advance': {'field': flow[0], 'flow': flow[1], 'label': flabel}, 'advanceLabel': advlabel, 'rows': rows}
    d.update(extra)
    return d


def col(key, label, tones=None, money=False):
    c = {'key': key, 'label': label}
    if tones: c.update(badge=1, tones=tones)
    if money: c['money'] = 1
    return c


def flt(*pairs): return [{'key': k, 'label': l} for k, l in pairs]


def note(title, text, tone='butter'): return {'type': 'note', 'tone': tone, 'title': title, 'text': text}


# ================================================================ Cargo
_Q = {'Not started': 'lav', 'Draft': 'butter', 'Sent': 'blue', 'Accepted': 'mint'}
_ENQ = [
    ('e1', 'Brightwave Trading', 'Cotton bath towels', '2 x 20ft containers', 'Not started', 'Imani', 'Asked for three towel weights and private-label packing.'),
    ('e2', 'Corvin Foods', 'Spice blends', '1,200 cartons', 'Draft', 'Imani', 'Needs a price on a retail pack and a bulk pack.'),
    ('e3', 'Meridian Home Goods', 'Ceramic tableware', '1 x 40ft container', 'Sent', 'Teodor', 'Quotation sent on shipping terms agreed in the first call.'),
    ('e4', 'Lantern Retail', 'Leather wallets', '4,000 pieces', 'Sent', 'Teodor', 'Comparing our price with two other suppliers.'),
    ('e5', 'Harlow & Pike', 'Steel cookware', '1 x 20ft container', 'Draft', 'Imani', 'Waiting for the supplier rate on a revised handle.'),
    ('e6', 'Tidewater Supply', 'Cotton bath towels', '800 cartons', 'Accepted', 'Teodor', 'Accepted last week. Order record created.'),
    ('e7', 'Quillon Textiles', 'Printed scarves', '6,500 pieces', 'Not started', 'Teodor', 'Sample request received, quotation to follow.'),
    ('e8', 'Northfield Imports', 'Spice blends', '2 x 20ft containers', 'Accepted', 'Imani', 'Accepted after one revision of the payment terms.'),
]
_enq_rows = [R(i, b, det(b, p + ', ' + q, [['Owner', o], ['Quotation status', s], ['Note', n]],
                          [('Today', 'Enquiry stored with the buyer record.'), ('Today', 'Next follow-up date set by the owner.')], tt='Buyer timeline'),
               buyer=b, product=p, qty=q, qstatus=s, owner=o) for i, b, p, q, s, o, n in _ENQ]

_SH = [
    ('p1', 'CG-101 · Brightwave Trading', 'Cotton bath towels', 'Booking', 31200, 'Space requested from the forwarder.'),
    ('p2', 'CG-102 · Tidewater Supply', 'Cotton bath towels', 'Stuffing', 18400, 'Stuffing date agreed with the supplier.'),
    ('p3', 'CG-103 · Northfield Imports', 'Spice blends', 'Documents', 26800, 'Invoice and packing list shared, two papers pending.'),
    ('p4', 'CG-104 · Meridian Home Goods', 'Ceramic tableware', 'Sailed', 42500, 'Marked sailed by the shipping coordinator.'),
    ('p5', 'CG-105 · Corvin Foods', 'Spice blends', 'Sailed', 19900, 'Marked sailed after the forwarder confirmed.'),
    ('p6', 'CG-106 · Lantern Retail', 'Leather wallets', 'Delivered', 22300, 'Delivery confirmed by the buyer.'),
    ('p7', 'CG-107 · Harlow & Pike', 'Steel cookware', 'Booking', 28700, 'Cut-off noted, supplier ready date pending.'),
]
_ship_cards = [dict(id=i, title=t, sub=p, meta='Order value, USD', stage=s, amount=a,
                    detail=det(t, p, [['Stage', s], ['Order value', '$%d' % a], ['Note', n]],
                               [('Today', 'Stage updated by the shipping coordinator.')], tt='Shipment timeline')) for i, t, p, s, a, n in _SH]


def _ship_steps(done, subs):
    names = ['Booking', 'Stuffing', 'Documents', 'Sailed', 'Delivered']
    return [{'label': n, 'sub': subs[k], 'state': 'done' if k < done else 'todo'} for k, n in enumerate(names)]


_DOCS = [
    ('d1', 'Commercial invoice', 'CG-103', 'Imani', 'Checked by team'),
    ('d2', 'Packing list', 'CG-103', 'Imani', 'Shared with forwarder'),
    ('d3', 'Booking confirmation', 'CG-103', 'Zubin', 'Checked by team'),
    ('d4', 'Certificate of origin', 'CG-103', 'Zubin', 'Pending'),
    ('d5', 'Insurance certificate', 'CG-103', 'Zubin', 'Prepared'),
    ('d6', 'Commercial invoice', 'CG-107', 'Imani', 'Prepared'),
    ('d7', 'Packing list', 'CG-107', 'Imani', 'Pending'),
    ('d8', 'Inspection report', 'CG-107', 'Zubin', 'Pending'),
    ('d9', 'Draft bill of lading', 'CG-107', 'Zubin', 'Pending'),
]
_DS = {'Pending': 'peach', 'Prepared': 'butter', 'Shared with forwarder': 'blue', 'Checked by team': 'mint'}
_doc_rows = [R(i, d + ' · ' + s, det(d, 'Shipment ' + s, [['Owner', o], ['Status', st], ['Purpose', 'Coordination only: the team confirms the contents with its advisers.']],
                                        [('Earlier', 'Document added to the shipment checklist.')], tt='Document timeline'),
               doc=d, ship=s, owner=o, dstatus=st) for i, d, s, o, st in _DOCS]

_REC = [
    ('r1', 'Meridian Home Goods', 'INV-2041', 42500, 'Overdue', 'Reminder sent'),
    ('r2', 'Lantern Retail', 'INV-2038', 22300, 'Due this week', 'Awaiting payment'),
    ('r3', 'Corvin Foods', 'INV-2044', 19900, 'Not yet due', 'Awaiting payment'),
    ('r4', 'Tidewater Supply', 'INV-2030', 9200, 'Overdue', 'Awaiting payment'),
    ('r5', 'Northfield Imports', 'INV-2027', 26800, 'Not yet due', 'Received'),
    ('r6', 'Brightwave Trading', 'INV-2046', 15600, 'Not yet due', 'Awaiting payment'),
]
_rec_rows = [R(i, b + ' · ' + inv, det(b, inv, [['Amount', '$%d' % a], ['Due state', d], ['Follow-up', s]],
                                         [('Earlier', 'Invoice added to the receivables list.')], tt='Collection timeline'),
               buyer=b, inv=inv, amount=a, due=d, status=s) for i, b, inv, a, d, s in _REC]

CARGO = {'title': 'Cargo: export coordination dashboard', 'theme': 'table', 'tabs': [
    tab('enq', 'Buyer enquiries',
        [kpi(('Not started', cnt('enq', 'qstatus', 'Not started'), 'Quotation not begun', 0), ('Drafts', cnt('enq', 'qstatus', 'Draft'), 'Quotation in preparation', 0),
             ('Sent', cnt('enq', 'qstatus', 'Sent'), 'Waiting for the buyer', 0), ('Accepted', cnt('enq', 'qstatus', 'Accepted'), 'Ready to become orders', 0))],
        [table('enq', 'Buyer enquiry pipeline', 'Filter by quotation status or owner, then open a buyer.',
               [col('buyer', 'Buyer'), col('product', 'Product'), col('qty', 'Quantity'), col('qstatus', 'Quotation status', _Q), col('owner', 'Owner')],
               flt(('qstatus', 'Quotation status'), ('owner', 'Owner')), ('qstatus', ['Not started', 'Draft', 'Sent', 'Accepted']), 'Quotation', 'Move quotation forward', _enq_rows)]),
    tab('ship', 'Shipments',
        [kpi(('Booking', cnt('ship', 'stage', 'Booking'), 'Space being arranged', 0), ('Stuffing', cnt('ship', 'stage', 'Stuffing'), 'Goods being loaded', 0),
             ('Documents', cnt('ship', 'stage', 'Documents'), 'Papers being gathered', 0), ('Sailed', cnt('ship', 'stage', 'Sailed'), 'On the way to buyers', 0))],
        [{'id': 'ship', 'type': 'kanban', 'title': 'Shipments by stage', 'sub': 'Stages are updated by your team and the forwarder. Open a shipment to move it along.',
          'field': 'stage', 'stages': ['Booking', 'Stuffing', 'Documents', 'Sailed', 'Delivered'], 'advanceLabel': 'Move to next stage', 'cards': _ship_cards}],
        [{'id': 'st1', 'type': 'stepper', 'title': 'Timeline: CG-103, spice blends', 'sub': 'Mark each stage done in order.', 'actionLabel': 'Mark next stage done',
          'steps': _ship_steps(2, ['Space confirmed', 'Loaded at the supplier', 'Two papers pending', 'After documents are shared', 'Buyer confirms receipt'])},
         {'id': 'st2', 'type': 'stepper', 'title': 'Timeline: CG-104, ceramic tableware', 'sub': 'Mark each stage done in order.', 'actionLabel': 'Mark next stage done',
          'steps': _ship_steps(4, ['Space confirmed', 'Loaded and counted', 'Papers shared and checked', 'Forwarder confirmed sailing', 'Awaiting buyer receipt'])}]),
    tab('docs', 'Documents',
        [note('Coordination aid only.', 'This checklist shows which papers your team has prepared and shared. It does not check what a document must contain and is not compliance advice.')],
        [kpi(('Pending', cnt('docs', 'dstatus', 'Pending'), 'Not yet prepared', 0), ('Prepared', cnt('docs', 'dstatus', 'Prepared'), 'Ready to share', 0),
             ('Shared', cnt('docs', 'dstatus', 'Shared with forwarder'), 'With the forwarder', 0), ('Checked', cnt('docs', 'dstatus', 'Checked by team'), 'Reviewed internally', 0))],
        [table('docs', 'Documentation checklist', 'Filter by shipment or status, then move each paper along.',
               [col('doc', 'Document'), col('ship', 'Shipment'), col('owner', 'Owner'), col('dstatus', 'Status', _DS)],
               flt(('ship', 'Shipment'), ('dstatus', 'Status')), ('dstatus', ['Pending', 'Prepared', 'Shared with forwarder', 'Checked by team']), 'Document', 'Move to next status', _doc_rows)]),
    tab('rec', 'Receivables',
        [kpi(('Open balance', {'comp': 'rec', 'sum': 'amount', 'not': {'status': 'Received'}}, 'Not yet received', 1),
             ('Overdue', {'comp': 'rec', 'sum': 'amount', 'where': {'due': 'Overdue'}, 'not': {'status': 'Received'}}, 'Past the due date', 1),
             ('Received', {'comp': 'rec', 'sum': 'amount', 'where': {'status': 'Received'}}, 'Marked received', 1))],
        [table('rec', 'Receivables list', 'Filter by due state, then record a reminder or a payment.',
               [col('buyer', 'Buyer'), col('inv', 'Invoice'), col('amount', 'Amount', money=True),
                col('due', 'Due state', {'Not yet due': 'blue', 'Due this week': 'butter', 'Overdue': 'peach'}),
                col('status', 'Follow-up', {'Awaiting payment': 'butter', 'Reminder sent': 'lav', 'Received': 'mint'})],
               flt(('due', 'Due state'), ('status', 'Follow-up')), ('status', ['Awaiting payment', 'Reminder sent', 'Received']), 'Follow-up', 'Move to next step', _rec_rows)]),
]}

# ================================================================ Fleet
_TRIPS = [
    ('t1', 'T-2101 · Aldine Hardware', 'Depot to Site B', 'Booked', 'Vehicle not yet allocated', 1850),
    ('t2', 'T-2102 · Cobalt Packaging', 'Depot to Warehouse 4', 'Booked', 'Pickup tomorrow morning', 920),
    ('t3', 'T-2103 · Fernhill Grocers', 'Depot to Store 12', 'Allocated', 'V3 with driver Reza', 640),
    ('t4', 'T-2104 · Ironbridge Steel', 'Yard to Plant 2', 'Allocated', 'V5 with driver Lena', 2400),
    ('t5', 'T-2105 · Aldine Hardware', 'Depot to Site A', 'In transit', 'V1 with driver Omar', 1320),
    ('t6', 'T-2106 · Sable Textiles', 'Mill to Depot', 'In transit', 'V2 with driver Priya', 1100),
    ('t7', 'T-2107 · Fernhill Grocers', 'Depot to Store 7', 'Delivered', 'V4 with driver Joel', 580),
    ('t8', 'T-2108 · Cobalt Packaging', 'Depot to Warehouse 1', 'Delivered', 'V3 with driver Reza', 760),
    ('t9', 'T-2109 · Ironbridge Steel', 'Yard to Plant 5', 'Exception', 'Delay reported by driver call', 1980),
    ('t10', 'T-2110 · Sable Textiles', 'Depot to Store 3', 'Exception', 'Consignee refused two cartons', 840),
]
_trip_cards = [dict(id=i, title=t, sub=r, meta=m, stage=s, amount=a,
                    detail=det(t, r, [['Stage', s], ['Allocation', m], ['Freight', '$%d' % a],
                                      ['Status source', 'Dispatcher, from driver and customer updates']],
                               [('Today', 'Status recorded by the dispatcher.')], tt='Trip timeline')) for i, t, r, s, m, a in _TRIPS]

_VEH = [
    ('v1', 'V1', 'Closed truck', 'Omar', 'On trip', 'Back tomorrow'),
    ('v2', 'V2', 'Closed truck', 'Priya', 'On trip', 'Back today'),
    ('v3', 'V3', 'Open truck', 'Reza', 'Available', 'Now'),
    ('v4', 'V4', 'Mini truck', 'Joel', 'Available', 'Now'),
    ('v5', 'V5', 'Flatbed', 'Lena', 'Allocated', 'Loading today'),
    ('v6', 'V6', 'Mini truck', 'Sam', 'In workshop', 'Two days'),
    ('v7', 'V7', 'Open truck', 'Nia', 'Allocated', 'Loading tomorrow'),
]
_vh_rows = [R(i, v + ' · ' + d, det(v, t + ', driver ' + d, [['Availability', a], ['Free from', f], ['Source', 'Updated by the dispatcher']],
                                       [('Earlier', 'Availability recorded after the last trip.')], tt='Vehicle timeline'),
              vehicle=v, vtype=t, driver=d, avail=a, free=f) for i, v, t, d, a, f in _VEH]

_POD = [
    ('q1', 'T-2107', 'Fernhill Grocers', 'Today', 'Received'),
    ('q2', 'T-2108', 'Cobalt Packaging', 'Today', 'Pending'),
    ('q3', 'T-2099', 'Aldine Hardware', 'Yesterday', 'Pending'),
    ('q4', 'T-2097', 'Sable Textiles', 'Yesterday', 'Received'),
    ('q5', 'T-2094', 'Ironbridge Steel', 'Two days ago', 'Pending'),
    ('q6', 'T-2092', 'Fernhill Grocers', 'Two days ago', 'Received'),
]
_pod_rows = [R(i, t + ' · ' + c, det(c, 'Trip ' + t, [['Delivered', d], ['Proof of delivery', s], ['Held up', 'Billing waits for the signed copy']],
                                       [('Earlier', 'Trip marked delivered by the dispatcher.')], tt='Delivery timeline'),
               trip=t, customer=c, delivered=d, pod=s) for i, t, c, d, s in _POD]

_BILL = [
    ('b1', 'Fernhill Grocers', 'T-2107', 580, 'Billed'),
    ('b2', 'Sable Textiles', 'T-2097', 1250, 'Collected'),
    ('b3', 'Fernhill Grocers', 'T-2092', 610, 'Collected'),
    ('b4', 'Cobalt Packaging', 'T-2108', 760, 'Not billed'),
    ('b5', 'Aldine Hardware', 'T-2099', 1480, 'Not billed'),
    ('b6', 'Ironbridge Steel', 'T-2094', 2150, 'Billed'),
]
_bill_rows = [R(i, c + ' · ' + t, det(c, 'Freight bill for ' + t, [['Amount', '$%d' % a], ['Status', s]],
                                        [('Earlier', 'Trip completed and added to billing.')], tt='Billing timeline'),
                customer=c, trip=t, amount=a, status=s) for i, c, t, a, s in _BILL]
_PAY = [
    ('y1', 'Hired vehicle, partner A', 'Trip T-2106', 700, 'Due'),
    ('y2', 'Driver advance', 'Trip T-2105', 150, 'Paid'),
    ('y3', 'Tyre repair', 'Vehicle V6', 320, 'Scheduled'),
    ('y4', 'Hired vehicle, partner B', 'Trip T-2104', 950, 'Due'),
]
_pay_rows = [R(i, p + ' · ' + r, det(p, r, [['Amount', '$%d' % a], ['Status', s]], [('Earlier', 'Payable added by the billing team.')], tt='Payable timeline'),
               payee=p, ref=r, amount=a, status=s) for i, p, r, a, s in _PAY]

FLEET = {'title': 'Fleet: dispatch and delivery dashboard', 'theme': 'board', 'tabs': [
    tab('trips', 'Trip board',
        [note('Status comes from people, not satellites.', 'Trip stages are entered by the dispatcher from driver and customer updates. Fleet shows no live map and does not read vehicle location.')],
        [kpi(('Booked', cnt('trips', 'stage', 'Booked'), 'Waiting for allocation', 0), ('Allocated', cnt('trips', 'stage', 'Allocated'), 'Vehicle and driver set', 0),
             ('In transit', cnt('trips', 'stage', 'In transit'), 'On the road', 0), ('Exceptions', cnt('trips', 'stage', 'Exception'), 'Need a decision', 0))],
        [{'id': 'trips', 'type': 'kanban', 'title': 'Trips by status', 'sub': 'Open a trip to see its allocation and move it along.', 'field': 'stage',
          'stages': ['Booked', 'Allocated', 'In transit', 'Delivered', 'Exception'], 'flow': ['Booked', 'Allocated', 'In transit', 'Delivered'],
          'holdLabel': 'Exception is resolved by the dispatcher', 'advanceLabel': 'Move to next status', 'cards': _trip_cards}]),
    tab('veh', 'Vehicles and drivers',
        [kpi(('Available', cnt('veh', 'avail', 'Available'), 'Ready for a booking', 0), ('Allocated', cnt('veh', 'avail', 'Allocated'), 'Loading soon', 0),
             ('On trip', cnt('veh', 'avail', 'On trip'), 'Away from the depot', 0), ('In workshop', cnt('veh', 'avail', 'In workshop'), 'Not available', 0))],
        [table('veh', 'Vehicle and driver availability', 'Filter by availability or vehicle type before allocating a booking.',
               [col('vehicle', 'Vehicle'), col('vtype', 'Type'), col('driver', 'Driver'),
                col('avail', 'Availability', {'Available': 'mint', 'Allocated': 'butter', 'On trip': 'blue', 'In workshop': 'peach'}), col('free', 'Free from')],
               flt(('avail', 'Availability'), ('vtype', 'Vehicle type')), ('avail', ['Available', 'Allocated', 'On trip']), 'Availability', 'Move to next status', _vh_rows,
               holdLabel='Workshop status is set by the dispatcher')]),
    tab('pod', 'Proof of delivery',
        [kpi(('Received', cnt('pod', 'pod', 'Received'), 'Signed copy in hand', 0), ('Pending', cnt('pod', 'pod', 'Pending'), 'Billing is waiting', 0))],
        [table('pod', 'Proof-of-delivery status', 'Filter by status, then mark a copy as received.',
               [col('trip', 'Trip'), col('customer', 'Customer'), col('delivered', 'Delivered'), col('pod', 'Proof of delivery', {'Pending': 'peach', 'Received': 'mint'})],
               flt(('pod', 'Proof of delivery'), ('customer', 'Customer')), ('pod', ['Pending', 'Received']), 'Proof of delivery', 'Mark as received', _pod_rows)]),
    tab('bill', 'Billing and collections',
        [kpi(('Not billed', {'comp': 'bill', 'sum': 'amount', 'where': {'status': 'Not billed'}}, 'Delivered, bill not raised', 1),
             ('Billed', {'comp': 'bill', 'sum': 'amount', 'where': {'status': 'Billed'}}, 'Waiting for payment', 1),
             ('Collected', {'comp': 'bill', 'sum': 'amount', 'where': {'status': 'Collected'}}, 'Marked collected', 1))],
        [table('bill', 'Freight billing and collections', 'Filter by billing status, then move each bill along.',
               [col('customer', 'Customer'), col('trip', 'Trip'), col('amount', 'Freight', money=True), col('status', 'Billing status', {'Not billed': 'peach', 'Billed': 'butter', 'Collected': 'mint'})],
               flt(('status', 'Billing status'), ('customer', 'Customer')), ('status', ['Not billed', 'Billed', 'Collected']), 'Billing', 'Move to next status', _bill_rows)],
        [table('pay', 'Payables', 'Hired vehicles, advances and repairs the team still has to pay.',
               [col('payee', 'Payee'), col('ref', 'Reference'), col('amount', 'Amount', money=True), col('status', 'Status', {'Due': 'butter', 'Scheduled': 'blue', 'Paid': 'mint'})],
               flt(('status', 'Status')), ('status', ['Due', 'Scheduled', 'Paid']), 'Payable', 'Move to next status', _pay_rows)]),
]}

# ================================================================ Works
_STG = ['Planned', 'Material', 'In production', 'QC', 'Ready', 'Dispatched']
_STT = {'Planned': 'lav', 'Material': 'butter', 'In production': 'blue', 'QC': 'peach', 'Ready': 'mint', 'Dispatched': 'mint'}
_PO = [
    ('o1', 'WO-501', 'Gear housing', 'Alder Machinery', 120, 'Planned', 'Next Monday'),
    ('o2', 'WO-502', 'Steel bracket', 'Brisk Fittings', 600, 'Material', 'This Friday'),
    ('o3', 'WO-503', 'Pump casing', 'Calder Pumps', 80, 'Material', 'Next Tuesday'),
    ('o4', 'WO-504', 'Drive shaft', 'Alder Machinery', 200, 'In production', 'This Thursday'),
    ('o5', 'WO-505', 'Valve body', 'Dunmore Valves', 150, 'In production', 'Next Wednesday'),
    ('o6', 'WO-506', 'Flange set', 'Brisk Fittings', 400, 'QC', 'Tomorrow'),
    ('o7', 'WO-507', 'Pump casing', 'Calder Pumps', 60, 'Ready', 'Today'),
    ('o8', 'WO-508', 'Gear housing', 'Alder Machinery', 90, 'Dispatched', 'Delivered Monday'),
]
_po_rows = [R(i, w + ' · ' + p, det(w, p + ' for ' + c, [['Quantity', str(q)], ['Stage', s], ['Delivery', d], ['Source', 'Stage updated by the production supervisor']],
                                      [('Today', 'Work order created from the sales order.')], tt='Order timeline'),
              wo=w, product=p, customer=c, qty=q, stage=s, due=d) for i, w, p, c, q, s, d in _PO]
_MAT = [
    ('m1', 'Mild steel sheet', 'WO-502', '600 kg', 'Short'),
    ('m2', 'Cast iron billets', 'WO-503', '300 kg', 'On order'),
    ('m3', 'Alloy steel rod', 'WO-504', '250 kg', 'Available'),
    ('m4', 'Brass bar stock', 'WO-505', '180 kg', 'Available'),
    ('m5', 'Fasteners, M10', 'WO-501', '800 pieces', 'Short'),
    ('m6', 'Gasket sheet', 'WO-503', '40 sheets', 'On order'),
    ('m7', 'Packing cartons', 'WO-507', '60 cartons', 'Available'),
]
_mat_rows = [R(i, m + ' · ' + w, det(m, 'Needed for ' + w, [['Quantity needed', q], ['Status', s], ['Action', 'Purchase request raised by the stores team']],
                                       [('Today', 'Requirement worked out from the work order.')], tt='Material timeline'),
               material=m, wo=w, need=q, mstatus=s) for i, m, w, q, s in _MAT]
_JW = [
    ('j1', 'JW-31', 'Heat treatment', 'Vendor Kestrel', 'WO-504', 'To send'),
    ('j2', 'JW-32', 'Surface plating', 'Vendor Orchid', 'WO-506', 'Out at vendor'),
    ('j3', 'JW-33', 'Powder coating', 'Vendor Kestrel', 'WO-507', 'Received back'),
    ('j4', 'JW-34', 'Machining of flanges', 'Vendor Tallis', 'WO-506', 'Out at vendor'),
    ('j5', 'JW-35', 'Heat treatment', 'Vendor Orchid', 'WO-505', 'To send'),
]
_jw_rows = [R(i, j + ' · ' + p, det(j, p + ' by ' + v, [['Work order', w], ['Status', s], ['Next step', 'Quantity is counted when material comes back']],
                                      [('Earlier', 'Job work challan prepared by the stores team.')], tt='Job-work timeline'),
              job=j, process=p, vendor=v, wo=w, jstatus=s) for i, j, p, v, w, s in _JW]
_QC = [
    ('c1', 'Lot 506-A', 'WO-506', 'Dimension check', 'Pending', 'Inspector Hale'),
    ('c2', 'Lot 506-B', 'WO-506', 'Visual check', 'Pass', 'Inspector Hale'),
    ('c3', 'Lot 504-A', 'WO-504', 'Hardness check', 'Pass', 'Inspector Ruiz'),
    ('c4', 'Lot 507-A', 'WO-507', 'Pressure test', 'Pass', 'Inspector Ruiz'),
    ('c5', 'Lot 505-A', 'WO-505', 'Dimension check', 'Fail', 'Inspector Hale'),
    ('c6', 'Lot 508-A', 'WO-508', 'Final inspection', 'Pass', 'Inspector Ruiz'),
    ('c7', 'Lot 503-A', 'WO-503', 'Visual check', 'Pending', 'Inspector Hale'),
]
_qc_rows = [R(i, lot + ' · ' + chk, det(lot, chk + ' for ' + w, [['Result', r], ['Inspector', n], ['Next step', 'Rework or acceptance decided by the quality team']],
                                          [('Today', 'Check entered by the inspector.')], tt='Quality timeline'),
              lot=lot, wo=w, check=chk, result=r, inspector=n) for i, lot, w, chk, r, n in _QC]

WORKS = {'title': 'Works: production dashboard', 'theme': 'table', 'tabs': [
    tab('prod', 'Production orders',
        [kpi(('In production', cnt('po', 'stage', 'In production'), 'On the shop floor', 0), ('In QC', cnt('po', 'stage', 'QC'), 'Awaiting checks', 0),
             ('Ready', cnt('po', 'stage', 'Ready'), 'Waiting for dispatch', 0), ('Dispatched', cnt('po', 'stage', 'Dispatched'), 'Sent to customers', 0))],
        [table('po', 'Production orders', 'Filter by stage or customer, then open a work order to move it along.',
               [col('wo', 'Work order'), col('product', 'Product'), col('customer', 'Customer'), col('qty', 'Qty'), col('stage', 'Stage', _STT), col('due', 'Delivery')],
               flt(('stage', 'Stage'), ('customer', 'Customer')), ('stage', _STG), 'Production stage', 'Move to next stage', _po_rows)],
        [{'id': 'stg', 'type': 'bars', 'title': 'Work orders at each stage', 'sub': 'Bars follow the table above as orders move.',
          'items': [{'label': s, 'bind': cnt('po', 'stage', s), 'value': 0} for s in _STG]}]),
    tab('mat', 'Material',
        [kpi(('Available', cnt('mat', 'mstatus', 'Available'), 'Ready for the floor', 0), ('Short', cnt('mat', 'mstatus', 'Short'), 'Needs a purchase request', 0),
             ('On order', cnt('mat', 'mstatus', 'On order'), 'Waiting for the supplier', 0))],
        [table('mat', 'Material status', 'Filter by status, then record the next step for each item.',
               [col('material', 'Material'), col('wo', 'Work order'), col('need', 'Needed'), col('mstatus', 'Status', {'Available': 'mint', 'Short': 'peach', 'On order': 'butter'})],
               flt(('mstatus', 'Status'), ('wo', 'Work order')), ('mstatus', ['Short', 'On order', 'Available']), 'Material', 'Move to next status', _mat_rows)]),
    tab('jw', 'Job work',
        [kpi(('To send', cnt('jw', 'jstatus', 'To send'), 'Ready to go out', 0), ('Out at vendor', cnt('jw', 'jstatus', 'Out at vendor'), 'Waiting to return', 0),
             ('Received back', cnt('jw', 'jstatus', 'Received back'), 'Counted in stores', 0))],
        [table('jw', 'Job-work out and in tracker', 'Filter by vendor or status, then record each movement.',
               [col('job', 'Job'), col('process', 'Process'), col('vendor', 'Vendor'), col('wo', 'Work order'),
                col('jstatus', 'Status', {'To send': 'lav', 'Out at vendor': 'butter', 'Received back': 'mint'})],
               flt(('jstatus', 'Status'), ('vendor', 'Vendor')), ('jstatus', ['To send', 'Out at vendor', 'Received back']), 'Job work', 'Move to next step', _jw_rows)]),
    tab('qc', 'Quality',
        [kpi(('Pass', cnt('qc', 'result', 'Pass'), 'Accepted lots', 0), ('Fail', cnt('qc', 'result', 'Fail'), 'Sent for rework', 0), ('Pending', cnt('qc', 'result', 'Pending'), 'Not yet checked', 0))],
        [table('qc', 'Quality check tally', 'Filter by result, then record a pending check as passed.',
               [col('lot', 'Lot'), col('wo', 'Work order'), col('check', 'Check'), col('result', 'Result', {'Pass': 'mint', 'Fail': 'peach', 'Pending': 'butter'}), col('inspector', 'Inspector')],
               flt(('result', 'Result'), ('inspector', 'Inspector')), ('result', ['Pending', 'Pass']), 'Quality check', 'Record as passed', _qc_rows,
               holdLabel='Failed lots go to rework, outside this demo')]),
]}

# ================================================================ Talent
_VAC = [
    ('a1', 'Arden Logistics', 'Warehouse supervisor', 3, 1, 'Part filled'),
    ('a2', 'Birch & Co', 'Accounts assistant', 2, 0, 'Open'),
    ('a3', 'Calloway Retail', 'Store manager', 1, 1, 'Filled'),
    ('a4', 'Dorrance Health Supplies', 'Sales executive', 5, 2, 'Part filled'),
    ('a5', 'Elmstead Foods', 'Quality analyst', 2, 0, 'Open'),
    ('a6', 'Fairlane Systems', 'Support engineer', 4, 4, 'Filled'),
]
_vac_rows = [R(i, c + ' · ' + r, det(c, r, [['Openings', str(o)], ['Filled so far', str(f)], ['Fill progress', '%d of %d' % (f, o)]],
                                       [('Earlier', 'Vacancy added after the client brief.')], tt='Vacancy timeline'),
               client=c, role=r, openings=o, filled=f, progress='%d of %d' % (f, o), vstatus=s) for i, c, r, o, f, s in _VAC]
_CAN = [
    ('k1', 'Rhea Mallory', 'Warehouse supervisor', 'Arden Logistics', 'Sourced'),
    ('k2', 'Tomas Berg', 'Accounts assistant', 'Birch & Co', 'Sourced'),
    ('k3', 'Leila Okafor', 'Sales executive', 'Dorrance Health Supplies', 'Screened'),
    ('k4', 'Daniel Voss', 'Quality analyst', 'Elmstead Foods', 'Screened'),
    ('k5', 'Mina Castellan', 'Warehouse supervisor', 'Arden Logistics', 'Interview'),
    ('k6', 'Arjun Weller', 'Sales executive', 'Dorrance Health Supplies', 'Interview'),
    ('k7', 'Sofia Lindqvist', 'Accounts assistant', 'Birch & Co', 'Offer'),
    ('k8', 'Harun Pell', 'Sales executive', 'Dorrance Health Supplies', 'Offer'),
    ('k9', 'Greta Novak', 'Store manager', 'Calloway Retail', 'Joined'),
    ('k10', 'Owen Fairfax', 'Support engineer', 'Fairlane Systems', 'Joined'),
]
_can_cards = [dict(id=i, title=n, sub=r, meta='For ' + c, stage=s,
                   detail=det(n, r, [['Client', c], ['Stage', s], ['Recruiter', 'Assigned from the team rota']],
                              [('Today', 'Candidate record created from the database.'), ('Today', 'Stage updated by the recruiter.')], tt='Candidate timeline')) for i, n, r, c, s in _CAN]
_INT = [
    ('n1', '09:30', 'Mina Castellan', 'Warehouse supervisor, Arden Logistics', 'Scheduled'),
    ('n2', '11:00', 'Arjun Weller', 'Sales executive, Dorrance Health Supplies', 'Scheduled'),
    ('n3', '13:30', 'Leila Okafor', 'Sales executive, Dorrance Health Supplies', 'Scheduled'),
    ('n4', '15:00', 'Daniel Voss', 'Quality analyst, Elmstead Foods', 'Scheduled'),
    ('n5', '16:30', 'Rhea Mallory', 'Warehouse supervisor, Arden Logistics', 'Scheduled'),
]
_int_items = [dict(id=i, time=t, title=n, sub=s, status=st,
                   detail=det(n, s, [['Time', t], ['Format', 'Set by the recruiter with the client'], ['Reminder', 'Candidate and client reminded the day before']],
                              [('Yesterday', 'Interview slot agreed with the client.')], tt='Interview timeline')) for i, t, n, s, st in _INT]
_REP = [
    ('p1', 'Greta Novak', 'Calloway Retail', 'Joined three weeks ago', 'Within window'),
    ('p2', 'Owen Fairfax', 'Fairlane Systems', 'Joined eight weeks ago', 'Ending this week'),
    ('p3', 'Ines Calder', 'Fairlane Systems', 'Joined eleven weeks ago', 'Window closed'),
    ('p4', 'Pavel Orlov', 'Fairlane Systems', 'Left after two weeks', 'Replacement requested'),
    ('p5', 'Yara Benning', 'Arden Logistics', 'Joined five weeks ago', 'Within window'),
]
_rep_rows = [R(i, n + ' · ' + c, det(n, c, [['Joining', j], ['Window status', s], ['Terms', 'Replacement window as agreed with the client']],
                                       [('Earlier', 'Joining confirmed and window started.')], tt='Placement timeline'),
               candidate=n, client=c, joined=j, wstatus=s) for i, n, c, j, s in _REP]
_INV = [
    ('i1', 'Calloway Retail', 'Store manager placement', 4200, 'Sent'),
    ('i2', 'Fairlane Systems', 'Support engineer placements', 9600, 'Paid'),
    ('i3', 'Arden Logistics', 'Warehouse supervisor placement', 3100, 'Draft'),
    ('i4', 'Dorrance Health Supplies', 'Sales executive placements', 5800, 'Sent'),
    ('i5', 'Birch & Co', 'Accounts assistant placement', 2400, 'Draft'),
]
_inv_rows = [R(i, c + ' · ' + d, det(c, d, [['Amount', '$%d' % a], ['Status', s], ['Basis', 'Invoice raised after joining is confirmed']],
                                       [('Earlier', 'Placement fee added to invoicing.')], tt='Invoice timeline'),
               client=c, item=d, amount=a, status=s) for i, c, d, a, s in _INV]

TALENT = {'title': 'Talent: placement dashboard', 'theme': 'cards', 'tabs': [
    tab('vac', 'Vacancies',
        [kpi(('Open', cnt('vac', 'vstatus', 'Open'), 'No one placed yet', 0), ('Part filled', cnt('vac', 'vstatus', 'Part filled'), 'Some openings filled', 0), ('Filled', cnt('vac', 'vstatus', 'Filled'), 'All openings filled', 0))],
        [table('vac', 'Vacancy list with fill progress', 'Filter by status or client, then update a vacancy.',
               [col('client', 'Client'), col('role', 'Role'), col('openings', 'Openings'), col('progress', 'Filled'),
                col('vstatus', 'Fill status', {'Open': 'lav', 'Part filled': 'butter', 'Filled': 'mint'})],
               flt(('vstatus', 'Fill status'), ('client', 'Client')), ('vstatus', ['Open', 'Part filled', 'Filled']), 'Fill status', 'Move to next status', _vac_rows)]),
    tab('cand', 'Candidates',
        [kpi(('Sourced', cnt('cand', 'stage', 'Sourced'), 'In the database', 0), ('Interview', cnt('cand', 'stage', 'Interview'), 'With clients', 0),
             ('Offer', cnt('cand', 'stage', 'Offer'), 'Waiting to accept', 0), ('Joined', cnt('cand', 'stage', 'Joined'), 'Placed with clients', 0))],
        [{'id': 'cand', 'type': 'kanban', 'title': 'Candidates by stage', 'sub': 'Open a candidate to see the client and move them along.', 'field': 'stage',
          'stages': ['Sourced', 'Screened', 'Interview', 'Offer', 'Joined'], 'advanceLabel': 'Move to next stage', 'cards': _can_cards}]),
    tab('int', 'Interviews',
        [{'id': 'cal', 'type': 'schedule', 'layout': 'day', 'title': 'Interview calendar for today', 'tones': {'Scheduled': 'butter', 'Attended': 'blue', 'Feedback in': 'mint'},
          'advance': {'field': 'status', 'flow': ['Scheduled', 'Attended', 'Feedback in'], 'label': 'Interview'}, 'advanceLabel': 'Move to next status',
          'groups': [{'title': 'Today', 'sub': 'Five interviews', 'items': _int_items}]}]),
    tab('rep', 'Replacements and invoices',
        [table('rep', 'Replacement-window tracker', 'Filter by window status to see which placements need attention.',
               [col('candidate', 'Candidate'), col('client', 'Client'), col('joined', 'Joining'),
                col('wstatus', 'Window status', {'Within window': 'mint', 'Ending this week': 'butter', 'Window closed': 'blue', 'Replacement requested': 'peach'})],
               flt(('wstatus', 'Window status'), ('client', 'Client')), ('wstatus', ['Within window', 'Ending this week', 'Window closed']), 'Window', 'Move to next status', _rep_rows,
               holdLabel='A replacement search is handled as a new vacancy')],
        [table('inv', 'Invoice and collection status', 'Filter by status, then move each invoice along.',
               [col('client', 'Client'), col('item', 'Placement'), col('amount', 'Fee', money=True), col('status', 'Status', {'Draft': 'lav', 'Sent': 'butter', 'Paid': 'mint'})],
               flt(('status', 'Status'), ('client', 'Client')), ('status', ['Draft', 'Sent', 'Paid']), 'Invoice', 'Move to next status', _inv_rows)]),
]}

DASH4 = {'cargo': CARGO, 'fleet': FLEET, 'works': WORKS, 'talent': TALENT}
