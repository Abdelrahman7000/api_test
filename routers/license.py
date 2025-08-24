# routers/license.py
# This is your existing license router, now updated to be secure.
from fastapi import APIRouter, HTTPException, Depends, Query
from db import get_connection
from typing import Optional, Annotated
from routers.auth import get_current_user # Import the security dependency

router = APIRouter()

@router.get("/licenses")
def get_licenses_info(
    # The new dependency that requires a valid JWT token.
    current_user: Annotated[str, Depends(get_current_user)],
    license_number: Optional[str] = Query(default=None) 
):
    """
    Retrieves license information from the database.
    This endpoint is now protected and requires a valid token.
    """
    # The rest of your code remains the same, but now it will only run
    # if a valid token is provided and successfully validated.
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    SELECT  l.license_id,
            l.id,
            c.labelar,
            l.DECISION_DATE_M,
            l.PERIOD,
            l.ISSUE_DATE_M,
            l.END_DATE_M,
            l.MINING_COMPLEXE_CODE,
            l.LICENSENUMBER,
            l.location,
            l.INV_COMMERCIAL_REG_NO,
            l.companyname,
            l.CR_NATIONAL_ID,
            string_agg(m.MINERALNAME,', ') AS MINERALNAME_EN,
            string_agg(m.MINERALNAME_AR,', ') AS MINERALNAME_AR
    FROM ESNAD_STG.integration.new_license l
    JOIN ESNAD_STG.integration.new_license_material lm on l.LICENSE_ID=lm.LICENSE_ID
    JOIN ESNAD_STG.integration.new_minerals m on m.MINERAL_ID=lm.MINERAL_ID
    JOIN integration.new_license_category c on l.lic_type=c.id
    GROUP BY  l.license_id,l.id,c.labelar,l.DECISION_DATE_M,l.PERIOD,l.ISSUE_DATE_M,l.END_DATE_M,l.MINING_COMPLEXE_CODE,
             l.LICENSENUMBER,l.location,l.INV_COMMERCIAL_REG_NO,l.companyname,l.CR_NATIONAL_ID
    """
    
    if license_number:
        query += " HAVING l.LICENSENUMBER = ?"
        cursor.execute(query, (license_number,))
    else:
        cursor.execute(query)

    rows = cursor.fetchall()

    if not rows:
        raise HTTPException(status_code=404, detail="No licenses found")

    # Convert to dictionary
    columns = [column[0] for column in cursor.description]
    result = [dict(zip(columns, row)) for row in rows]
    return result

@router.get("/license_details/")
def get_license_details(
                        # The new dependency that requires a valid JWT token.
                        current_user: Annotated[str, Depends(get_current_user)],
                        license_number: Optional[str] = Query(default=None)):
    
    conn = get_connection()
    cursor = conn.cursor()

    base_query = """
        with license_detailed_location as(
                SELECT 
                    l.LICENSENUMBER,

                    -- Distinct City Names
                    ca.CityNames,

                    -- Distinct Region Names
                    ra.RegionNames,

                    -- Coordinate lists (with or without duplicates)
                    STRING_AGG(ob.X_COORDINATE, ' , ') AS X_COORDINATES,
                    STRING_AGG(ob.Y_COORDINATE, ' , ') AS Y_COORDINATES

                FROM ESNAD_STG.integration.new_license l

                JOIN ESNAD_STG.integration.new_license_city lc 
                    ON lc.license_id = l.LICENSE_ID

                JOIN ESNAD_STG.integration.new_license_region lr 
                    ON lr.license_id = l.LICENSE_ID

                JOIN ESNAD_STG.integration.new_city c 
                    ON c.city_code = lc.city_id

                JOIN ESNAD_STG.integration.new_region r 
                    ON r.code = lr.principality_id

                JOIN ESNAD_STG.integration.new_object_coordinates ob 
                    ON ob.LICENSENUMBER = l.LICENSENUMBER

                -- Distinct city names
                CROSS APPLY (
                    SELECT STRING_AGG(c2.desc_a, ' , ') AS CityNames
                    FROM (
                        SELECT DISTINCT c1.desc_a
                        FROM ESNAD_STG.integration.new_license_city lc1
                        JOIN ESNAD_STG.integration.new_city c1 ON c1.city_code = lc1.city_id
                        WHERE lc1.license_id = l.LICENSE_ID
                    ) AS c2
                ) ca

                -- Distinct region names
                CROSS APPLY (
                    SELECT STRING_AGG(r2.namear, ' , ') AS RegionNames
                    FROM (
                        SELECT DISTINCT r1.namear
                        FROM ESNAD_STG.integration.new_license_region lr1
                        JOIN ESNAD_STG.integration.new_region r1 ON r1.code = lr1.principality_id
                        WHERE lr1.license_id = l.LICENSE_ID
                    ) AS r2
                ) ra

                GROUP BY 
                    l.LICENSENUMBER, 
                    ca.CityNames, 
                    ra.RegionNames
        ),
	
	    license_details as (
	
                SELECT  
                    l.license_id,
                    l.id,
                    c.labelar,
                    l.DECISION_DATE_M,
                    l.PERIOD,
                    l.ISSUE_DATE_M,
                    l.END_DATE_M,
                    l.MINING_COMPLEXE_CODE,
                    l.LICENSENUMBER,
                    l.location,
                    l.INV_COMMERCIAL_REG_NO,
                    l.companyname,
                    l.CR_NATIONAL_ID,
                    string_agg(m.MINERALNAME,' , ') AS MINERALNAME_EN,
                    string_agg(m.MINERALNAME_AR,' , ') AS MINERALNAME_AR,
                    l.source
                FROM ESNAD_STG.integration.new_license l
                JOIN ESNAD_STG.integration.new_license_material lm on l.LICENSE_ID=lm.LICENSE_ID
                JOIN ESNAD_STG.integration.new_minerals m on m.MINERAL_ID=lm.MINERAL_ID
                JOIN integration.new_license_category c on l.lic_type=c.id
                GROUP BY  l.license_id,l.id,c.labelar,l.DECISION_DATE_M,l.PERIOD,l.ISSUE_DATE_M,l.END_DATE_M,l.MINING_COMPLEXE_CODE,
                        l.LICENSENUMBER,l.location,l.INV_COMMERCIAL_REG_NO,l.companyname,l.CR_NATIONAL_ID,l.source
	)
	
	SELECT distinct	
			ld.id,
			ld.licensenumber,
			ld.labelar,
			ld.DECISION_DATE_M,
			ld.PERIOD,
			ld.ISSUE_DATE_M,
			ld.END_DATE_M,
			ld.MINING_COMPLEXE_CODE,
			ld.location,
			ld.INV_COMMERCIAL_REG_NO,
			ld.companyname,
			ld.CR_NATIONAL_ID,
			c.COMMERCIALNO,
			c.CRTYPE,
			loc.CityNames,
			loc.RegionNames,
			loc.X_COORDINATES,
			loc.Y_COORDINATES,
			ld.source
	FROM license_details ld 
	LEFT JOIN license_detailed_location loc on ld.licensenumber=loc.licensenumber
	LEFT JOIN ESNAD_STG.integration.new_company c on c.companyname=ld.companyname
    
    """

    # If license_number is provided, add a WHERE clause
    if license_number:
        base_query += " WHERE ld.LICENSENUMBER = ?"
        cursor.execute(base_query, (license_number,))
    else:
        cursor.execute(base_query)

    rows = cursor.fetchall()

    if not rows:
        raise HTTPException(status_code=404, detail="No license(s) found")

    columns = [column[0] for column in cursor.description]
    results = [dict(zip(columns, row)) for row in rows]

    return results