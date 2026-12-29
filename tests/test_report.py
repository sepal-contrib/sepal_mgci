import json
from io import BytesIO
from pathlib import Path

import pandas as pd
import pytest

import component.parameter.module_parameter as param
import component.scripts as cs
import component.scripts.sub_a as sub_a
import component.scripts.sub_b as sub_b
import tests.test_result as test
from tests.fake_sepal import fake_sepal_client
from component.parameter.index_parameters import (
    sub_a_landtype_cols,
    sub_a_cols,
    sub_b_landtype_cols,
    sub_b_perc_cols,
)

details = {"geo_area_name": "", "ref_area": "", "source_detail": ""}
reporting_years_sub_a = cs.get_sub_a_break_points(test.sub_a_year)
transition_matrix = str(param.TRANSITION_MATRIX_FILE)


@pytest.fixture()
def results() -> dict:
    return json.loads(
        Path("tests/test_output_result/result_antioquia.json").read_text()
    )


def test_parse_to_year_a(results):
    """Test get_result_from_year"""
    result = cs.parse_to_year_a(results, reporting_years_sub_a, 2000)
    assert len(result) == 18


def test_fill_parsed_df(results):
    """Test fill_parsed_df"""

    parsed_df = cs.parse_to_year_a(results, reporting_years_sub_a, 2000)
    filled_df = sub_a.fill_parsed_df(parsed_df)

    # We expect to have 4 cols: belt_class, lc_class, sum, and key
    # and also 40 rows, one for each combination of belt_class and lc_class

    assert filled_df.shape == (40, 4)


def test_get_report_sub_a_landtype(results):

    parsed_df = cs.parse_to_year_a(results, reporting_years_sub_a, 2000)
    report = sub_a.get_report(parsed_df, 2000, **details, land_type=True)

    # We always will expect to have 55 rows to each country report
    # Also, we expect to have 18 columns for each land type

    assert len(sub_a_landtype_cols) == 18
    assert report.shape == (55, len(sub_a_landtype_cols))


def test_get_report_sub_a_mgci(results):

    parsed_df = cs.parse_to_year_a(results, reporting_years_sub_a, 2000)
    report = sub_a.get_report(parsed_df, 2000, **details, land_type=False)

    # We always will expect to have 55 columns to each country report
    # Also, we expect to have 17 columns for each land type
    assert set(report["BIOCLIMATIC_BELT"].unique()) == {
        "Alpine",
        "Montane",
        "Nival",
        "Remaining mountain area",
        "Total",
    }
    assert len(sub_a_cols) == 17
    assert report.shape == (55, len(sub_a_cols))


def test_get_report_pdma_area(results):
    years = {"baseline": [2000, 2015]}
    parsed_df = cs.parse_sub_b_year(results, years)

    report = sub_b.get_report(
        parsed_df, years, transition_matrix=transition_matrix, **details, area=True
    )

    assert len(sub_b_landtype_cols) == 19
    assert report.shape == (5, len(sub_b_landtype_cols))


def test_get_report_pdma_pt(results):
    years = {"baseline": [2000, 2015]}
    parsed_df = cs.parse_sub_b_year(results, years)
    report = sub_b.get_report(
        parsed_df, years, transition_matrix=transition_matrix, **details, area=False
    )
    assert len(sub_b_perc_cols) == 17
    assert report.shape == (5, len(sub_b_perc_cols))


def test_export_reports_uploads_the_workbook_to_sepal(results):
    client, server = fake_sepal_client()
    folder = "module_results/sdg_indicators/15.4.2/reports/SDG1542_test"
    # the fixture only holds the 2000 sub A result
    reporting_years = cs.get_sub_a_break_points({1: test.sub_a_year[1]})

    cs.export_reports(
        results,
        reporting_years,
        test.sub_b_year,
        **details,
        transition_matrix=transition_matrix,
        report_folder=folder,
        session_id="s1",
        which="sub_a",
        sepal_client=client,
    )

    assert folder in server.folders
    workbook = pd.ExcelFile(
        BytesIO(server.files[f"{folder}/SDG1542_tests1_sub_a.xlsx"])
    )
    assert workbook.sheet_names == [
        "Table1_ER_MTN_TOTL",
        "Table2_ER_MTN_GRNCOV",
        "Table3_ER_MTN_GRNCVI",
    ]


def test_interpolation_keeps_classes_present_in_one_year_only():
    # Earth Engine leaves out empty groups, so a class or belt missing from one
    # year has zero area there and must interpolate towards 0, not vanish.
    results = {
        "2000": {
            "sub_a": [
                {"biobelt": 4, "groups": [{"lc": 4, "sum": 100}, {"lc": 1, "sum": 10}]}
            ]
        },
        "2010": {
            "sub_a": [
                {"biobelt": 4, "groups": [{"lc": 4, "sum": 110}]},
                {"biobelt": 3, "groups": [{"lc": 4, "sum": 7}]},
            ]
        },
    }
    reporting_years = cs.get_sub_a_break_points(
        {1: {"asset": "a", "year": 2000}, 2: {"asset": "b", "year": 2010}}
    )

    parsed_df = cs.parse_to_year_a(results, reporting_years, 2005)

    areas = {(row.belt_class, row.lc_class): row.sum for row in parsed_df.itertuples()}
    assert areas == pytest.approx({(4, 4): 105.0, (4, 1): 5.0, (3, 4): 3.5})


@pytest.mark.parametrize("which", ["sub_a", "sub_b", "both"])
def test_an_aoi_without_mountain_belts_reports_every_belt_as_missing(which, tmp_path):
    # Earth Engine returns empty groups when no pixel of the AOI is in a belt.
    sub_a_year = {1: {"asset": "a", "year": 2000}, 2: {"asset": "b", "year": 2010}}
    sub_b_year = {
        "baseline": {
            "base": {"asset": "a", "year": 2000},
            "report": {"asset": "c", "year": 2015},
        },
        2: {"asset": "d", "year": 2018},
    }
    categories = [
        "baseline_degradation",
        "final_degradation",
        "baseline_transition",
        "report_transition",
    ]
    results = {
        "2000": {"sub_a": []},
        "2010": {"sub_a": []},
        "2000_2015_2018": {category: [] for category in categories},
    }

    path = cs.export_reports(
        results,
        cs.get_sub_a_break_points(sub_a_year),
        sub_b_year,
        **details,
        transition_matrix=transition_matrix,
        report_folder=str(tmp_path),
        session_id="s1",
        which=which,
    )

    tables = pd.read_excel(path, sheet_name=None, keep_default_na=False)
    assert len(tables) == {"sub_a": 3, "sub_b": 2, "both": 5}[which]
    for table in tables.values():
        assert set(table.BIOCLIMATIC_BELT) == {
            "Nival",
            "Alpine",
            "Montane",
            "Remaining mountain area",
            "Total",
        }
        assert set(table.OBS_VALUE) == {"NA"}
        assert set(table.NATURE) == {"N"}
        assert set(table.OBS_STATUS) == {"M"}
    for name in {"Table4_ER_MTN_DGRDA", "Table5_ER_MTN_DGRDP"} & set(tables):
        # one row per belt plus the total, for the baseline and the report period
        assert tables[name].TIME_PERIOD.tolist() == [2015] * 5 + [2018] * 5
        assert set(tables[name].OBS_VALUE_NET) == {"NA"}


def test_sub_b_time_detail_starts_at_the_baseline_start(results, tmp_path):
    # The report rows hold the final degradation, which includes the baseline.
    values = results["2000_2015_2018"]
    sub_b_year = {
        "baseline": {
            "base": {"asset": "a", "year": 2005},
            "report": {"asset": "b", "year": 2015},
        },
        2: {"asset": "c", "year": 2018},
        3: {"asset": "d", "year": 2021},
    }

    path = cs.export_reports(
        {"2005_2015_2018": values, "2005_2015_2021": values},
        {},
        sub_b_year,
        **details,
        transition_matrix=transition_matrix,
        report_folder=str(tmp_path),
        session_id="s1",
        which="sub_b",
    )

    tables = pd.read_excel(path, sheet_name=None, keep_default_na=False)
    assert len(tables) == 2
    for table in tables.values():
        periods = table[["TIME_PERIOD", "TIME_DETAIL"]].drop_duplicates()
        assert periods.values.tolist() == [
            [2015, "2005-2015"],
            [2018, "2005-2018"],
            [2021, "2005-2021"],
        ]
