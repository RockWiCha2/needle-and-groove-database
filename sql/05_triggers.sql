-- Original trigger, preserved without changes.
CREATE TRIGGER prevent_negative_stock
BEFORE UPDATE OF stock_quantity ON Records
FOR EACH ROW
WHEN NEW.stock_quantity < 0
BEGIN
    SELECT RAISE(ABORT, 'Stock quantity cannot be negative');
END;
