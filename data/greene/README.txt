Who Owns Greene County? Data downloads
Julian Giordano, https://oakforest.juliangiordano.com/  (December 2026)

Source: Greene County Assessment Office parcel records (via Vision Government Solutions), accessed 17-18 November 2026, and the map's own parcel shapes (Pennsylvania DEP PA_Parcels). Classification of coal companies by the author; method on the About page.

Files
- greene_coal_surface_parcels.csv: every surface record owned by a coal company (1,342 records). Columns: pid (county parcel ID), taxid, owner (as recorded), coal_owner_class (Iron Senergy & predecessors / Other coal company / Duquesne Light (Warwick Mine)), acres (county listed acres), count_acres (yes = counted in the published acreage totals), use_code and use_desc (county land use), year_built, assessment, n_sales, latest_sale_date, latest_sale_price, latest_book_page (deed book/page), url (county record card).
- greene_coal_surface_parcels.geojson: the same records with their map shapes (1,283; 59 records have no shape), WGS84.
- greene_coal_company_purchases.csv: every sale in the county's online sales history where the buyer is a coal company (3,747 rows): pid, taxid, sale_date, buyer (as recorded), buyer_coal_class, price (as recorded), book_page.
- greene_ownership_summary.csv: number of counted records and listed acres by rights type (surface, coal rights, oil and gas rights) and owner type.

Limits
- Assessment records show the owner of record for taxation, not legal title. Acres are the county's listed acres.
- The online sales histories mostly begin in the 1980s and hold at most five sales per parcel. Prices are as recorded: $0 and nominal sums ($1, $10) are common and are not market prices; a deed covering several parcels may show one total.
- "Coal company" = a company whose main business is coal, or its land company or affiliate, or land bought or used for coal mining. Utilities, gas companies and contractors are not counted as coal.
- Sellers are not listed in the purchases file; the map shows them one parcel at a time.

Corrections: julian.giordano1@gmail.com
