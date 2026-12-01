-- Transcribed from portfolio section 4.2; absent from the supplied database.
-- Apply once, after the original numbered exports. No data changes.
CREATE TRIGGER prevent_ordered_record_deletion
BEFORE DELETE ON Records
FOR EACH ROW
WHEN EXISTS (
    SELECT 1 FROM OrderItems
    WHERE OrderItems.record_id = OLD.record_id
)
BEGIN
    SELECT RAISE(ABORT, 'Cannot delete a record with existing orders');
END;
