let
    Source = Csv.Document(File.Contents("C:\ruta\data\marketing_performance.csv"), [Delimiter=",", Encoding=65001]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted, {{"date", type date}, {"spend", type number}, {"impressions", Int64.Type}, {"clicks", Int64.Type},
        {"leads", Int64.Type}, {"qualified_leads", Int64.Type}, {"customers", Int64.Type}, {"revenue", type number}})
in
    Typed
