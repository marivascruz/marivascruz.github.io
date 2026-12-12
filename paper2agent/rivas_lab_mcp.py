#!/usr/bin/env python3
"""
Unified Rivas Lab Paper2Agent MCP Server (All 7 Agentic AI Websites on marivascruz.github.io)
Portal: https://marivascruz.github.io/#paper2agent
Registry: https://marivascruz.github.io/paper2agent/registry.json

Connects Claude Code, Claude Desktop, Cursor, Gemini CLI, Windsurf, or Antigravity
to all seven Stanford Rivas Lab agentic AI websites in one zero-dependency MCP server:
  1. multimer-interface-metaregression  — Biological Assemblies, PPI/DNA Interfaces & PAE-Weighted 3D Meta-Regression
  2. mechanistic-spatial-metaregression — Mechanistic 3D Spatial Meta-Regression (RaSP ddG + ESM-1b + AF)
  3. spatial-metaregression             — 3D Spatial Bayesian Meta-Regression on AlphaFold Pockets
  4. bayesian-betabinom-metaregression  — Two-Equation BBMR (IBD & Epi25)
  5. height-bayesian-metaregression     — Standing Height Exact Conjugate BGMR (N = 826,066 WES)
  6. bipex-bayesian-metaregression      — BipEx v2 Bipolar Disorder BBMR (64,435 cases / 168,101 ctrls)
  7. polygenic-risk-atlas               — 813-Trait GRCh38 Sparse Polygenic Risk Atlas (1000G Z_norm2)
"""

from __future__ import annotations

import argparse
import inspect
import json
import math
import os
import sys
import urllib.request
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

SERVER_NAME = "rivas-lab-paper2agent"
SERVER_VERSION = "1.2.0"
PROTOCOL_VERSION = "2024-11-05"

HUB_BASE_URL = "https://marivascruz.github.io"
CACHE_ROOT = Path.home() / ".cache" / "rivas-paper2agent"
WORKSPACE_ROOT = Path(__file__).resolve().parents[2]

PAPER_AGENTS: Dict[str, Dict[str, Any]] = {
    "multimer-interface-metaregression": {
        "site_id": "multimer-interface-metaregression",
        "name": "Multimer, PPI/DNA Interface & PAE-Weighted 3D Meta-Regression (q-sBBMR, q-sBGMR-RE, ppi-sBBMR, ppi-sBGMR-RE)",
        "paper_title": "Biological Assemblies, Protein-Protein and Nucleic-Acid Interfaces, and PAE-Weighted Three-Dimensional Spatial Meta-Regression Uncover Cross-Chain Disease Complexes Across 1.1 Million Exomes",
        "preprint_id": None,
        "site_url": "https://marivascruz.github.io/multimer-interface-metaregression/",
        "repo_url": "https://github.com/marivascruz/multimer-interface-metaregression",
        "package_url": "https://github.com/marivascruz/multimer-interface-metaregression",
        "metadata_url": "https://marivascruz.github.io/multimer-interface-metaregression/paper2agent/metadata.json",
        "mcp_script": "paper2agent/src/multimer_interface_mcp.py",
        "data_base_url": "https://marivascruz.github.io/multimer-interface-metaregression/data",
        "local_data_subdir": "docs/data",
    },
    "mechanistic-spatial-metaregression": {
        "site_id": "mechanistic-spatial-metaregression",
        "name": "Mechanistic 3D Spatial Bayesian Meta-Regression (m-sBBMR & m-sBGMR-RE)",
        "paper_title": "Mechanistic Three-Dimensional Spatial Bayesian Meta-Regression Disentangles Folding Stability, Functional Pockets, and Purifying Selection Across 1.1 Million Exomes",
        "preprint_id": None,
        "site_url": "https://marivascruz.github.io/mechanistic-spatial-metaregression/",
        "repo_url": "https://github.com/marivascruz/mechanistic-spatial-metaregression",
        "package_url": "https://github.com/marivascruz/mechanistic-spatial-metaregression",
        "metadata_url": "https://marivascruz.github.io/mechanistic-spatial-metaregression/paper2agent/metadata.json",
        "mcp_script": "paper2agent/src/mechanistic_spatial_mcp.py",
        "data_base_url": "https://marivascruz.github.io/mechanistic-spatial-metaregression/data",
        "local_data_subdir": "docs/data",
    },
    "spatial-metaregression": {
        "site_id": "spatial-metaregression",
        "name": "3D Spatial Bayesian Meta-Regression",
        "paper_title": "Three-Dimensional Spatial Bayesian Meta-Regression on AlphaFold Structures Uncovers Missed Disease Signals",
        "preprint_id": "MEDRXIV/2026/369718",
        "site_url": "https://marivascruz.github.io/spatial-metaregression/",
        "repo_url": "https://github.com/marivascruz/spatial-metaregression",
        "package_url": "https://github.com/marivascruz/sbmr",
        "metadata_url": "https://marivascruz.github.io/spatial-metaregression/paper2agent/metadata.json",
        "mcp_script": "paper2agent/src/spatial_metaregression_mcp.py",
        "data_base_url": "https://marivascruz.github.io/spatial-metaregression/data",
        "local_data_subdir": "docs/data",
    },
    "bayesian-betabinom-metaregression": {
        "site_id": "bayesian-betabinom-metaregression",
        "name": "Bayesian Beta-Binomial Meta-Regression (IBD & Epi25)",
        "paper_title": "Covariate-Informed Bayesian Beta-Binomial Meta-Regression Eliminates Giant-Gene Drift and Uncovers Missed Rare-Variant Disease Genes",
        "preprint_id": None,
        "site_url": "https://marivascruz.github.io/bayesian-betabinom-metaregression/",
        "repo_url": "https://github.com/marivascruz/bayesian-betabinom-metaregression",
        "package_url": "https://github.com/marivascruz/betabinom-metaregression",
        "metadata_url": "https://marivascruz.github.io/bayesian-betabinom-metaregression/paper2agent/metadata.json",
        "mcp_script": "paper2agent/src/bbmr_ibd_epi25_mcp.py",
        "data_base_url": "https://marivascruz.github.io/bayesian-betabinom-metaregression/data",
        "local_data_subdir": "docs/data",
    },
    "height-bayesian-metaregression": {
        "site_id": "height-bayesian-metaregression",
        "name": "Standing Height Bayesian Gaussian Meta-Regression",
        "paper_title": "Exact Bayesian Gaussian Meta-Regression of 826,066 Exomes Uncovers 43 New Standing Height Genes",
        "preprint_id": None,
        "site_url": "https://marivascruz.github.io/height-bayesian-metaregression/",
        "repo_url": "https://github.com/marivascruz/height-bayesian-metaregression",
        "package_url": "https://github.com/marivascruz/gaussian-metaregression",
        "metadata_url": "https://marivascruz.github.io/height-bayesian-metaregression/paper2agent/metadata.json",
        "mcp_script": "paper2agent/src/height_bgmr_mcp.py",
        "data_base_url": "https://marivascruz.github.io/height-bayesian-metaregression/data",
        "local_data_subdir": "docs/data",
    },
    "bipex-bayesian-metaregression": {
        "site_id": "bipex-bayesian-metaregression",
        "name": "BipEx v2 Bipolar Meta-Regression",
        "paper_title": "Bayesian Beta-Binomial Meta-Regression Uncovers Calcium-Clearance and Valproate-Complex Risk Genes in Bipolar Disorder",
        "preprint_id": "BIORXIV/2026/770872",
        "site_url": "https://marivascruz.github.io/bipex-bayesian-metaregression/",
        "repo_url": "https://github.com/marivascruz/bipex-bayesian-metaregression",
        "package_url": "https://github.com/marivascruz/betabinom-metaregression",
        "metadata_url": "https://marivascruz.github.io/bipex-bayesian-metaregression/paper2agent/metadata.json",
        "mcp_script": "paper2agent/src/bipex_bbmr_mcp.py",
        "data_base_url": "https://marivascruz.github.io/bipex-bayesian-metaregression/data",
        "local_data_subdir": "docs/data",
    },
    "polygenic-risk-atlas": {
        "site_id": "polygenic-risk-atlas",
        "name": "813-Trait Polygenic Risk Atlas",
        "paper_title": "Whole-Genome GRCh38 Sparse Polygenic Risk Evaluation Across 813 Traits with 1000 Genomes PC1-10 Ancestry Calibration",
        "preprint_id": None,
        "site_url": "https://marivascruz.github.io/polygenic-risk-atlas/",
        "repo_url": "https://github.com/marivascruz/polygenic-risk-atlas",
        "package_url": None,
        "metadata_url": "https://marivascruz.github.io/polygenic-risk-atlas/paper2agent/metadata.json",
        "mcp_script": "paper2agent/src/prs_atlas_mcp.py",
        "data_base_url": "https://marivascruz.github.io/polygenic-risk-atlas/data",
        "local_data_subdir": "data",
    },
}

_MEM_CACHE: Dict[str, Any] = {}


def _load_site_json(site_id: str, rel_path: str) -> Any:
    ckey = f"{site_id}/{rel_path}"
    if ckey in _MEM_CACHE:
        return _MEM_CACHE[ckey]
    meta = PAPER_AGENTS[site_id]
    local_candidate = WORKSPACE_ROOT / site_id / meta["local_data_subdir"] / rel_path
    if local_candidate.is_file():
        data = json.loads(local_candidate.read_text(encoding="utf-8"))
        _MEM_CACHE[ckey] = data
        return data
    cache_file = CACHE_ROOT / site_id / rel_path
    if cache_file.is_file():
        data = json.loads(cache_file.read_text(encoding="utf-8"))
        _MEM_CACHE[ckey] = data
        return data
    url = f"{meta['data_base_url']}/{rel_path}"
    cache_file.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": f"{SERVER_NAME}/{SERVER_VERSION}"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        raw = resp.read().decode("utf-8")
    cache_file.write_text(raw, encoding="utf-8")
    data = json.loads(raw)
    _MEM_CACHE[ckey] = data
    return data


def _vol_to_diam(vol_a3: Optional[float]) -> Optional[float]:
    if vol_a3 is None or vol_a3 <= 0:
        return None
    return round((6.0 * float(vol_a3) / math.pi) ** (1.0 / 3.0), 2)


# =========================================================================
# UNIFIED CROSS-PAPER TOOLS
# =========================================================================

def list_paper_agents() -> Dict[str, Any]:
    """List all seven Rivas Lab agentic AI websites with Paper2Agent MCP support, interactive portals, and endpoints."""
    return {
        "hub": "Rivas Lab Paper2Agent Hub (Stanford DBDS)",
        "hub_url": f"{HUB_BASE_URL}/#paper2agent",
        "registry_url": f"{HUB_BASE_URL}/paper2agent/registry.json",
        "n_paper_agents": len(PAPER_AGENTS),
        "agents": list(PAPER_AGENTS.values()),
    }


def get_paper_agent_details(site_id: str) -> Dict[str, Any]:
    """Return full Paper2Agent metadata, calibration headline stats, and standalone MCP install commands for one site.

    Args:
        site_id: One of 'multimer-interface-metaregression', 'mechanistic-spatial-metaregression', 'spatial-metaregression', 'bayesian-betabinom-metaregression', 'height-bayesian-metaregression', 'bipex-bayesian-metaregression', 'polygenic-risk-atlas'.
    """
    sid = site_id.strip().lower()
    if sid not in PAPER_AGENTS:
        return {"error": f"Unknown site_id '{site_id}'. Valid values: {list(PAPER_AGENTS.keys())}"}
    info = dict(PAPER_AGENTS[sid])
    if sid == "multimer-interface-metaregression":
        p = _load_site_json(sid, "multimer_portal_data.json")
        info["headline_stats"] = {
            "bf_threshold": p.get("bf_threshold", 3.0),
            "filter_rule": p.get("filter_rule"),
            "n_proteins_any_interface": p["atlas"]["n_proteins_any_interface"],
            "n_bidirectional_ppi_pairs": p["atlas"]["n_total_bidirectional_ppi_pairs"],
            "n_afm_novel_ppi_pairs": p["atlas"]["n_afm_novel_ppi_pairs"],
            "n_dpam_domains": p["atlas"]["n_dpam_domains"],
            "n_real_full_pae_matrices": p["atlas"]["n_real_full_pae_matrices"],
            "n_complexes_3d": len(p["structures_index"]),
            "aggregate_power": p["aggregate_power"],
            "aggregate_calibration": p["aggregate_calibration"],
        }
    elif sid == "mechanistic-spatial-metaregression":
        p = _load_site_json(sid, "mechanistic_portal_data.json")
        bv = p.get("biophysical_validation", {})
        info["headline_stats"] = {
            "bf_threshold": p.get("bf_threshold", 3.0),
            "n_shared_proteins_rasp_esm1b": p["proteome_index"].get("shared_canonical_uniprot", p["proteome_index"].get("n_shared_proteins")),
            "n_variants_validated": bv.get("n_variants_total", bv.get("n_mapped_complete_missense")),
            "spearman_ddg_vs_esm1b": bv.get("spearman_ddg_vs_neg_esm1b", bv.get("spearman_corr", {}).get("ddg_rasp", {}).get("neg_esm1b")),
            "n_structures_3d": len(p["structures_index"]),
            "headline_totals": p.get("headline_totals", {}),
            "power_benchmarks": {
                k: {
                    "flat": v.get("n_unique_nonspatial_gt3", v.get("n_unique_flat_ge2")),
                    "v2": v.get("n_unique_v2_gt3", v.get("n_unique_v2_ge2")),
                    "v3_mech": v.get("n_unique_mech_gt3", v.get("n_unique_mech_ge2")),
                    "rescued_vs_ns": v.get("n_unique_rescued_mech_vs_ns"),
                    "new_vs_v2": v.get("n_unique_newly_rescued_vs_v2", v.get("n_newly_rescued_vs_v2")),
                }
                for k, v in p["power_benchmarks"].items()
            },
            "perm_null_fprs_gt3": {k: v.get("perm_fpr_mech_cond_gt3", v.get("perm_fpr_mech_cond_ge2")) for k, v in p["perm_nulls"].items()},
        }
    elif sid == "spatial-metaregression":
        p = _load_site_json(sid, "spatial_portal_data.json")
        info["headline_stats"] = {
            "bf_threshold": p.get("bf_threshold", 3.0),
            "filter_rule": p.get("filter_rule"),
            "n_pdbs": p["atlas"]["n_pdbs_processed"],
            "n_total_pockets": p["atlas"]["n_total_pockets"],
            "n_prime_pockets": p["atlas"]["n_pockets_D_ge_070"],
            "n_unique_3d_rescued_gt3": p.get("verified_counts", {}).get("total_unique_rescued_gt3"),
            "n_structures_3d": len(p["structures_index"]),
            "height_sbgmr_re_perm_fp_gt3": p["cohorts"]["height"]["perm_null"].get("perm_n_spatial_cond_gt3", 0),
        }
    elif sid == "bayesian-betabinom-metaregression":
        c = _load_site_json(sid, "calibration.json")
        info["headline_stats"] = {
            "n_cohorts": len(c["cohorts"]),
            "giant_genes_surviving": sum(r["giants_bf"] for r in c["cohorts"]),
            "total_discoveries": c["driver_counts"]["total_hits"],
            "clean_risk_hits": c["driver_counts"]["clean_risk_hits"],
            "novel_clean_risk_hits": c["driver_counts"]["novel_clean_risk_hits"],
        }
    elif sid == "height-bayesian-metaregression":
        s = _load_site_json(sid, "height_summary.json")
        info["headline_stats"] = {
            "n_samples": s["n_samples"],
            "n_genes_tested": s["n_genes_tested"],
            "counts": s["counts"],
        }
    elif sid == "bipex-bayesian-metaregression":
        c = _load_site_json(sid, "calibration.json")
        d = _load_site_json(sid, "discoveries_4axis.json")
        info["headline_stats"] = {
            "n_primary_discoveries": len(d),
            "n_new_primary": sum(1 for r in d if r.get("missed_portal") and r.get("direction") == "Risk (+)"),
            "cohorts": c.get("cohorts", []),
        }
    elif sid == "polygenic-risk-atlas":
        rd = _load_site_json(sid, "report_data.json")
        info["headline_stats"] = {
            "n_traits": len(rd.get("traits", [])),
            "liftover_audit": rd.get("meta", {}).get("liftover_audit", {}),
            "tier_counts": rd.get("meta", {}).get("tier_counts", {}),
        }
    return info


def search_gene_across_all_papers(gene: str) -> Dict[str, Any]:
    """Synthesize evidence for a single gene across ALL SEVEN Rivas Lab agentic AI websites simultaneously.

    Args:
        gene: HGNC gene symbol (e.g., 'DOT1L', 'CDAN1', 'DHDDS', 'GLIS2', 'ASH1L', 'PCSK5', 'SEL1L', 'CTSS', 'PTPN11', 'FGFR3', 'SCN1A', 'NOD2', 'ATP2A2', 'APOE').
    """
    gq = gene.strip().upper()
    dossier: Dict[str, Any] = {"gene": gq, "hits_by_paper": {}}

    # -1. Multimer, PPI/DNA Interface & PAE-Weighted 3D Meta-Regression
    qp = _load_site_json("multimer-interface-metaregression", "multimer_portal_data.json")
    qp_single = []
    for tkey, rows in qp.get("catalogs", {}).items():
        for r in rows:
            if str(r.get("gene_name", "")).upper() == gq:
                qp_single.append({
                    "trait": tkey,
                    "group": r.get("group"),
                    "log10_BF_flat": r.get("log10_BF_flat"),
                    "log10_BF_mono_unified": r.get("log10_BF_mono_unified"),
                    "best_multimer_bf": r.get("best_multimer_bf"),
                    "best_quat_ch": r.get("best_quat_ch"),
                    "is_interchain_ppi": r.get("is_interchain_ppi"),
                    "log10_BF_quat_unified": r.get("log10_BF_quat_unified"),
                    "log10_BF_quat_beyond_mono": r.get("log10_BF_quat_beyond_mono"),
                    "dominant_channel": r.get("dominant_channel"),
                    "top_partner_gene": r.get("top_partner_gene"),
                    "quat_rescued_vs_mono": r.get("quat_rescued_vs_mono"),
                })
    qp_ppi = []
    for tkey, rows in qp.get("ppi_complex_catalogs", {}).items():
        for r in rows:
            if str(r.get("gene1", "")).upper() == gq or str(r.get("gene2", "")).upper() == gq:
                qp_ppi.append({
                    "trait": tkey,
                    "group": r.get("group"),
                    "complex": f"{r.get('gene1')} <-> {r.get('gene2')}",
                    "source": r.get("source"),
                    "log10_BF_ppi_cond_m7": r.get("log10_BF_ppi_cond_m7"),
                    "log10_BF_ppi_beyond_mono": r.get("log10_BF_ppi_beyond_mono"),
                    "delta_synergy_log10BF": r.get("delta_synergy_log10BF"),
                })
    qp_3d = [
        s["id"] for s in qp.get("structures_index", [])
        if str(s.get("gene1", "")).upper() == gq or str(s.get("gene2", "")).upper() == gq
    ]
    if qp_single or qp_ppi or qp_3d:
        dossier["hits_by_paper"]["multimer-interface-metaregression"] = {
            "single_gene_quaternary_hits": qp_single,
            "coupled_ppi_complexes": qp_ppi,
            "exported_3d_complexes": qp_3d,
        }

    # 0. Mechanistic 3D Spatial Meta-Regression (RaSP ddG + ESM-1b + AF)
    mp = _load_site_json("mechanistic-spatial-metaregression", "mechanistic_portal_data.json")
    mp_hits = []
    if isinstance(mp.get("catalog"), list):
        mp_iter = [(r.get("trait", ""), r) for r in mp["catalog"]]
    else:
        mp_iter = [(tkey, r) for tkey, rows in mp.get("catalogs", {}).items() for r in rows]
    for tkey, r in mp_iter:
        if str(r.get("gene_name", "")).upper() == gq:
            mp_hits.append({
                "trait": tkey,
                "group": r.get("group"),
                "log10_BF_v2_unified": r.get("log10_BF_v2_unified"),
                "log10_BF_mech_unified": r.get("log10_BF_mech_unified"),
                "log10_BF_mech_cond": r.get("log10_BF_mech_cond"),
                "delta_BF_mech_vs_v2": r.get("delta_BF_mech_vs_v2"),
                "mechanism_class": r.get("mechanism_class"),
                "therapeutic_modality": r.get("therapeutic_modality"),
                "winning_mech_channel": r.get("winning_mech_channel", r.get("dominant_channel")),
                "top_pocket_mean_ddg": r.get("top_pocket_mean_ddg"),
                "top_pocket_mean_esm1b": r.get("top_pocket_mean_esm1b"),
                "mech_newly_rescued_vs_v2": r.get("mech_newly_rescued_vs_v2"),
            })
    has_mech_3d = [s["id"] for s in mp.get("structures_index", []) if str(s.get("gene_name", "")).upper() == gq]
    if mp_hits or has_mech_3d:
        dossier["hits_by_paper"]["mechanistic-spatial-metaregression"] = {
            "catalog_hits": mp_hits,
            "exported_3d_structures": has_mech_3d,
        }

    # 1. Spatial 3D AlphaFold
    sp = _load_site_json("spatial-metaregression", "spatial_portal_data.json")
    sp_hits = []
    for tkey, rows in sp.get("catalogs", {}).items():
        for r in rows:
            if str(r.get("gene_name", "")).upper() == gq:
                sp_hits.append({
                    "trait": tkey,
                    "group": r.get("group"),
                    "nonspatial": r.get("nonspatial"),
                    "spatial_pocket": r.get("spatial_pocket"),
                    "spatial_cond": r.get("spatial_cond"),
                    "lovo": r.get("lovo"),
                    "druggability": r.get("druggability"),
                    "vol_A3": r.get("vol_A3"),
                    "eq_diameter_A": _vol_to_diam(r.get("vol_A3")),
                    "rescued": r.get("rescued"),
                    "opposing_pockets": r.get("opposing_pockets"),
                    "tractability": r.get("tractability"),
                })
    has_3d = [s["id"] for s in sp.get("structures_index", []) if str(s.get("gene_name", "")).upper() == gq]
    if sp_hits or has_3d:
        dossier["hits_by_paper"]["spatial-metaregression"] = {"catalog_hits": sp_hits, "exported_3d_structures": has_3d}

    # 2. IBD & Epi25 BBMR
    bb_rows = _load_site_json("bayesian-betabinom-metaregression", "discoveries_4axis.json")
    bb_hits = [
        {
            "dataset": r["dataset"],
            "cohort": r["cohort"],
            "bf_joint": r["bf_joint"],
            "primary_driver": r["primary_driver"],
            "direction": r["direction"],
            "qc_flag": r["qc_flag"],
            "missed_portal": r["missed_portal"],
        }
        for r in bb_rows if r["gene"].upper() == gq
    ]
    if bb_hits:
        dossier["hits_by_paper"]["bayesian-betabinom-metaregression"] = bb_hits

    # 3. Standing Height BGMR
    ht_rows = _load_site_json("height-bayesian-metaregression", "height_discoveries.json")
    ht_hits = [
        {
            "bf_joint": r["bf_joint"],
            "direction": r.get("direction"),
            "primary_driver": r.get("primary_driver"),
            "driver_effect_sd": r.get("driver_effect_sd"),
            "driver_effect_cm": r.get("driver_effect_cm"),
            "kosmicki_gene_p": r.get("kosmicki_gene_p"),
            "new_beyond_genep": r.get("new_beyond_genep", r.get("is_new_beyond_genep")),
        }
        for r in ht_rows if r["gene"].upper() == gq
    ]
    if ht_hits:
        dossier["hits_by_paper"]["height-bayesian-metaregression"] = ht_hits

    # 4. BipEx v2 Bipolar BBMR
    bx1 = _load_site_json("bipex-bayesian-metaregression", "discoveries_4axis.json")
    bx2 = _load_site_json("bipex-bayesian-metaregression", "discoveries_af0001_sensitivity.json")
    bx_hits = []
    for tag, rows in (("af001", bx1), ("af0001", bx2)):
        for r in rows:
            if r["gene"].upper() == gq:
                bx_hits.append({
                    "af_cutoff": tag,
                    "bf_joint": r["bf_joint"],
                    "primary_driver": r["primary_driver"],
                    "direction": r.get("direction"),
                    "missed_portal": r.get("missed_portal"),
                    "bio_note": r.get("bio_note"),
                })
    if bx_hits:
        dossier["hits_by_paper"]["bipex-bayesian-metaregression"] = bx_hits

    # 5. 813-Trait Polygenic Risk Atlas (landmark loci + variant drivers)
    rd = _load_site_json("polygenic-risk-atlas", "report_data.json")
    landmarks = [
        l for l in rd.get("meta", {}).get("landmark_loci", [])
        if gq in str(l.get("gene", "")).upper()
    ]
    vd = _load_site_json("polygenic-risk-atlas", "variant_drivers.json").get("drivers", {})
    trait_name_map = {t["pgs_id"]: t["trait_name"] for t in rd.get("traits", [])}
    prs_driver_hits = []
    for pgs_id, dlist in vd.items():
        for drv in dlist:
            genes_toks = [tok.strip().upper() for tok in str(drv.get("gene", "")).replace(",", "/").split("/")]
            if gq in genes_toks:
                prs_driver_hits.append({
                    "pgs_id": pgs_id,
                    "trait_name": trait_name_map.get(pgs_id, pgs_id),
                    "rsid": drv.get("rsid"),
                    "gene": drv.get("gene"),
                    "z_contrib": drv.get("z_contrib"),
                })
                break
    prs_driver_hits.sort(key=lambda x: abs(float(x.get("z_contrib") or 0.0)), reverse=True)
    if landmarks or prs_driver_hits:
        dossier["hits_by_paper"]["polygenic-risk-atlas"] = {
            "landmark_loci": landmarks,
            "n_prs_traits_with_variant_driver": len(prs_driver_hits),
            "top_prs_trait_drivers": prs_driver_hits[:10],
        }

    dossier["n_papers_with_evidence"] = len(dossier["hits_by_paper"])
    return dossier


def query_site_discoveries(
    site_id: str,
    query: Optional[str] = None,
    trait_or_cohort: Optional[str] = None,
    limit: int = 20,
) -> Dict[str, Any]:
    """Query top discoveries or traits from any of the seven Rivas Lab agentic AI websites.

    Args:
        site_id: Target website ID (see `list_paper_agents`).
        query: Optional gene symbol or trait name substring filter.
        trait_or_cohort: Optional trait ('bipolar', 'epilepsy', 'ibd', 'height'), cohort ('CD', 'DEE', 'GGE', ...), or PRS domain filter.
        limit: Maximum entries to return (default 20).
    """
    sid = site_id.strip().lower()
    cap = max(1, min(int(limit), 100))
    q = query.strip().lower() if query else None
    tc = trait_or_cohort.strip().lower() if trait_or_cohort else None

    if sid == "multimer-interface-metaregression":
        qp = _load_site_json(sid, "multimer_portal_data.json")
        rows = []
        for k, v in qp.get("catalogs", {}).items():
            if tc and tc != k.lower():
                continue
            for r in v:
                if q and q not in str(r.get("gene_name", "")).lower():
                    continue
                item = dict(r)
                item["trait_key"] = k
                item["record_type"] = "multimer_only_discovery"
                rows.append(item)
        rows.sort(key=lambda r: float(r.get("best_multimer_bf") or r.get("log10_BF_quat_unified") or -99), reverse=True)
        return {
            "site_id": sid,
            "bf_threshold": qp.get("bf_threshold", 3.0),
            "filter_rule": qp.get("filter_rule"),
            "coupled_ppi_gt3_count": 0,
            "max_observed_ppi_bf": qp.get("max_observed_ppi_bf", 2.72),
            "total_matching": len(rows),
            "items": rows[:cap],
        }

    if sid == "mechanistic-spatial-metaregression":
        mp = _load_site_json(sid, "mechanistic_portal_data.json")
        rows = []
        if isinstance(mp.get("catalog"), list):
            mp_iter = [(str(r.get("trait", "")), r) for r in mp["catalog"]]
        else:
            mp_iter = [(k, r) for k, v in mp.get("catalogs", {}).items() for r in v]
        for k, r in mp_iter:
            if tc and tc != k.lower():
                continue
            if q and q not in str(r.get("gene_name", "")).lower():
                continue
            item = dict(r)
            item["trait_key"] = k
            rows.append(item)
        rows.sort(key=lambda r: float(r.get("log10_BF_mech_unified") or -99), reverse=True)
        return {"site_id": sid, "bf_threshold": mp.get("bf_threshold", 3.0), "total_matching": len(rows), "items": rows[:cap]}

    if sid == "spatial-metaregression":
        sp = _load_site_json(sid, "spatial_portal_data.json")
        rows = []
        for k, v in sp.get("catalogs", {}).items():
            if tc and tc != k.lower():
                continue
            for r in v:
                if q and q not in str(r.get("gene_name", "")).lower():
                    continue
                item = dict(r)
                item["trait_key"] = k
                item["eq_diameter_A"] = _vol_to_diam(r.get("vol_A3"))
                rows.append(item)
        rows.sort(key=lambda r: float(r.get("best_spatial") or r.get("spatial_cond") or -99), reverse=True)
        return {"site_id": sid, "bf_threshold": sp.get("bf_threshold", 3.0), "filter_rule": sp.get("filter_rule"), "total_matching": len(rows), "items": rows[:cap]}

    if sid == "bayesian-betabinom-metaregression":
        rows = list(_load_site_json(sid, "discoveries_4axis.json"))
        if tc:
            rows = [r for r in rows if r["cohort"].lower() == tc or r["dataset"].lower() == tc]
        if q:
            rows = [r for r in rows if q in r["gene"].lower()]
        rows.sort(key=lambda r: float(r.get("bf_joint", -99)), reverse=True)
        return {"site_id": sid, "total_matching": len(rows), "items": rows[:cap]}

    if sid == "height-bayesian-metaregression":
        rows = list(_load_site_json(sid, "height_discoveries.json"))
        if tc:
            rows = [r for r in rows if tc in str(r.get("direction", "")).lower()]
        if q:
            rows = [r for r in rows if q in r["gene"].lower()]
        rows.sort(key=lambda r: float(r.get("bf_joint", -99)), reverse=True)
        return {"site_id": sid, "total_matching": len(rows), "items": rows[:cap]}

    if sid == "bipex-bayesian-metaregression":
        fn = "discoveries_af0001_sensitivity.json" if tc == "af0001" else "discoveries_4axis.json"
        rows = list(_load_site_json(sid, fn))
        if q:
            rows = [r for r in rows if q in r["gene"].lower()]
        rows.sort(key=lambda r: float(r.get("bf_joint", -99)), reverse=True)
        return {"site_id": sid, "total_matching": len(rows), "items": rows[:cap]}

    if sid == "polygenic-risk-atlas":
        rows = list(_load_site_json(sid, "report_data.json").get("traits", []))
        if tc:
            rows = [r for r in rows if tc in str(r.get("domain", "")).lower() or tc in str(r.get("category", "")).lower()]
        if q:
            rows = [r for r in rows if q in str(r.get("trait_name", "")).lower() or q in str(r.get("pgs_id", "")).lower()]
        rows.sort(key=lambda r: float(r.get("relevance_score") or -99), reverse=True)
        return {"site_id": sid, "total_matching": len(rows), "items": rows[:cap]}

    return {"error": f"Unknown site_id '{site_id}'. Valid values: {list(PAPER_AGENTS.keys())}"}


def inspect_3d_protein_pocket(gene: str, trait: Optional[str] = None, top_mutations: int = 8) -> Dict[str, Any]:
    """Inspect a spotlight protein's 3D AlphaFold pocket geometry, ligands, and top driving mutations from spatial-metaregression.

    Args:
        gene: Gene symbol (e.g., 'ASH1L', 'PCSK5', 'LOX', 'KMT2A', 'CTSS', 'CACNA1A', 'CAPN5', 'SEL1L', 'MINDY2').
        trait: Optional trait filter ('bipolar', 'epilepsy', 'ibd', 'height').
        top_mutations: Number of top driving mutations to return.
    """
    sp = _load_site_json("spatial-metaregression", "spatial_portal_data.json")
    gq = gene.strip().upper()
    tq = trait.strip().lower() if trait else None
    matches = [
        s for s in sp.get("structures_index", [])
        if str(s.get("gene_name", "")).upper() == gq and (not tq or str(s.get("trait", "")).lower() == tq)
    ]
    if not matches:
        return {"found": False, "gene": gene, "available_count": len(sp.get("structures_index", []))}
    entry = matches[0]
    struct = _load_site_json("spatial-metaregression", f"structures_3d/{Path(entry['file']).name}")
    variants = struct.get("variants", [])
    if str(entry.get("trait", "")).lower() == "height":
        variants = sorted(variants, key=lambda v: abs(float(v.get("z") or 0.0)) * (1.0 + float(v.get("pocket_prox") or 0.0)), reverse=True)
    else:
        variants = sorted(variants, key=lambda v: (float(v.get("ac_case") or 0) - 0.35 * float(v.get("ac_ctrl") or 0)) * (0.5 + float(v.get("am") or 0.0) + float(v.get("pocket_prox") or 0.0)), reverse=True)
    pockets = [
        {**{k: v for k, v in p.items() if k != "lining_res"}, "eq_diameter_A": _vol_to_diam(p.get("vol_A3"))}
        for p in struct.get("pockets", [])
    ]
    return {
        "found": True,
        "gene_name": struct.get("gene_name"),
        "trait": struct.get("trait"),
        "uniprot_id": struct.get("uniprot_id"),
        "protein_name": struct.get("protein_name"),
        "drugbank_drugs": struct.get("drugbank_drugs"),
        "metrics": struct.get("metrics"),
        "pockets": pockets,
        "top_driving_mutations": variants[: max(1, min(int(top_mutations), 25))],
    }


def search_prs_trait_and_drivers(query: str, include_drivers: bool = True, limit: int = 10) -> Dict[str, Any]:
    """Search the 813-Trait Polygenic Risk Atlas and optionally return top GRCh38 variant-level SNP drivers.

    Args:
        query: Trait name or PGS ID substring (e.g., 'Apolipoprotein B', 'Urate', 'Heel', 'PGS000672').
        include_drivers: If true, attach the top 10 GRCh38 variant drivers for the top matched trait.
        limit: Maximum matched traits to return.
    """
    rd = _load_site_json("polygenic-risk-atlas", "report_data.json")
    q = query.strip().lower()
    hits = [
        t for t in rd.get("traits", [])
        if q in str(t.get("trait_name", "")).lower() or q in str(t.get("pgs_id", "")).lower() or q in str(t.get("efo_label", "")).lower()
    ]
    hits.sort(key=lambda t: float(t.get("relevance_score") or -99), reverse=True)
    out: Dict[str, Any] = {"total_matching": len(hits), "traits": hits[: max(1, min(int(limit), 30))]}
    if include_drivers and hits:
        vd = _load_site_json("polygenic-risk-atlas", "variant_drivers.json").get("drivers", {})
        top_pgs = hits[0]["pgs_id"]
        out["top_trait_variant_drivers"] = {"pgs_id": top_pgs, "trait_name": hits[0]["trait_name"], "drivers": vd.get(top_pgs, [])[:10]}
    return out


RESOURCES: Dict[str, Dict[str, Any]] = {
    "paper://rivas-lab/registry": {
        "name": "Rivas Lab Paper2Agent Registry",
        "mimeType": "application/json",
        "description": "Complete machine-readable registry of all 7 Rivas Lab Paper2Agent MCP servers.",
        "loader": list_paper_agents,
    },
    "paper://rivas-lab/llms-txt": {
        "name": "Rivas Lab llms.txt Discovery Index",
        "mimeType": "text/plain",
        "description": "Concise LLM/agent discovery guide for marivascruz.github.io.",
        "loader": lambda: (
            (Path(__file__).resolve().parents[1] / "llms.txt").read_text(encoding="utf-8")
            if (Path(__file__).resolve().parents[1] / "llms.txt").is_file()
            else json.dumps(list_paper_agents(), indent=2)
        ),
    },
}

PROMPTS: Dict[str, Dict[str, Any]] = {
    "cross_paper_gene_dossier": {
        "description": "Generate an integrated multi-paper dossier for a gene across Mechanistic 3D (RaSP/ESM-1b), 3D AlphaFold pockets, IBD/Epi25, Standing Height, BipEx v2, and 813-Trait PRS.",
        "arguments": [{"name": "gene", "description": "HGNC gene symbol (e.g., FGFR3, SCN1A, PTPN11, PCSK5, ATP2A2, NOD2, APOE)", "required": True}],
        "builder": lambda args: (
            f"Call `search_gene_across_all_papers(gene='{args.get('gene', 'PCSK5')}')` and if exported in "
            f"spatial-metaregression also call `inspect_3d_protein_pocket(gene='{args.get('gene', 'PCSK5')}')`. "
            "Synthesize rare-variant, 3D structural pocket, biophysical RaSP ddG/ESM-1b mechanism, and polygenic evidence across all seven Rivas Lab portals."
        ),
    },
    "compare_spatial_vs_nonspatial_methods": {
        "description": "Compare non-spatial BBMR/BGMR, baseline 3D spatial sBBMR/sBGMR-RE, and mechanistic v3 m-sBBMR/m-sBGMR-RE across all four exome cohorts.",
        "arguments": [],
        "builder": lambda args: (
            "Call `list_paper_agents()` and `get_paper_agent_details(...)` across mechanistic-spatial-metaregression, "
            "spatial-metaregression, bayesian-betabinom-metaregression, height-bayesian-metaregression, and bipex-bayesian-metaregression "
            "to contrast calibration, giant-gene control, biophysical disentanglement, and rescued discoveries."
        ),
    },
    "reproduce_rivas_lab_discovery": {
        "description": "Walk through reproducing headline findings from any of the seven Rivas Lab agentic AI websites.",
        "arguments": [{"name": "site_id", "description": "Website ID (e.g., mechanistic-spatial-metaregression, spatial-metaregression, height-bayesian-metaregression)", "required": True}],
        "builder": lambda args: (
            f"Call `get_paper_agent_details(site_id='{args.get('site_id', 'mechanistic-spatial-metaregression')}')` and "
            f"`query_site_discoveries(site_id='{args.get('site_id', 'mechanistic-spatial-metaregression')}', limit=10)` "
            "to summarize the top findings, calibration controls, and open-source reproduction commands."
        ),
    },
}

TOOLS: Dict[str, Callable[..., Any]] = {
    "list_paper_agents": list_paper_agents,
    "get_paper_agent_details": get_paper_agent_details,
    "search_gene_across_all_papers": search_gene_across_all_papers,
    "query_site_discoveries": query_site_discoveries,
    "inspect_3d_protein_pocket": inspect_3d_protein_pocket,
    "search_prs_trait_and_drivers": search_prs_trait_and_drivers,
}


def _py_type_to_schema(ann: Any) -> Dict[str, Any]:
    s = str(ann)
    if ann is bool or "bool" in s:
        return {"type": "boolean"}
    if ann is int or ("int" in s and "float" not in s):
        return {"type": "integer"}
    if ann is float or "float" in s:
        return {"type": "number"}
    return {"type": "string"}


def _tool_descriptor(name: str, fn: Callable[..., Any]) -> Dict[str, Any]:
    sig = inspect.signature(fn)
    props: Dict[str, Any] = {}
    req: List[str] = []
    for pname, param in sig.parameters.items():
        props[pname] = _py_type_to_schema(param.annotation)
        if param.default is inspect.Parameter.empty:
            req.append(pname)
        elif param.default is not None:
            props[pname]["default"] = param.default
    doc = (inspect.getdoc(fn) or "").strip()
    return {
        "name": name,
        "description": doc.splitlines()[0] if doc else name,
        "inputSchema": {"type": "object", "properties": props, "required": req},
    }


def _handle_rpc(msg: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    method, req_id, params = msg.get("method"), msg.get("id"), (msg.get("params") or {})
    if method == "notifications/initialized":
        return None
    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": params.get("protocolVersion", PROTOCOL_VERSION),
                "capabilities": {"tools": {}, "resources": {}, "prompts": {}},
                "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
            },
        }
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": [_tool_descriptor(n, fn) for n, fn in TOOLS.items()]}}
    if method == "tools/call":
        tname = params.get("name")
        if tname not in TOOLS:
            return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Unknown tool: {tname}"}}
        try:
            res = TOOLS[tname](**(params.get("arguments") or {}))
            return {"jsonrpc": "2.0", "id": req_id, "result": {"content": [{"type": "text", "text": json.dumps(res, indent=2)}], "isError": False}}
        except Exception as exc:
            return {"jsonrpc": "2.0", "id": req_id, "result": {"content": [{"type": "text", "text": f"Tool error: {exc}"}], "isError": True}}
    if method == "resources/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"resources": [{"uri": u, "name": m["name"], "mimeType": m["mimeType"], "description": m["description"]} for u, m in RESOURCES.items()]}}
    if method == "resources/read":
        uri = params.get("uri")
        if uri not in RESOURCES:
            return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32602, "message": f"Unknown resource: {uri}"}}
        m = RESOURCES[uri]
        val = m["loader"]()
        text = val if isinstance(val, str) else json.dumps(val, indent=2)
        return {"jsonrpc": "2.0", "id": req_id, "result": {"contents": [{"uri": uri, "mimeType": m["mimeType"], "text": text}]}}
    if method == "prompts/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"prompts": [{"name": k, "description": v["description"], "arguments": v["arguments"]} for k, v in PROMPTS.items()]}}
    if method == "prompts/get":
        pname = params.get("name")
        if pname not in PROMPTS:
            return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32602, "message": f"Unknown prompt: {pname}"}}
        text = PROMPTS[pname]["builder"](params.get("arguments") or {})
        return {"jsonrpc": "2.0", "id": req_id, "result": {"description": PROMPTS[pname]["description"], "messages": [{"role": "user", "content": {"type": "text", "text": text}}]}}
    if req_id is None:
        return None
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Method not found: {method}"}}


def _run_stdio_loop() -> None:
    buf_in, buf_out = sys.stdin.buffer, sys.stdout.buffer
    while True:
        line = buf_in.readline()
        if not line:
            break
        stripped = line.strip()
        if not stripped:
            continue
        use_cl = False
        if stripped.lower().startswith(b"content-length:"):
            use_cl = True
            length = int(stripped.split(b":", 1)[1].strip())
            while True:
                hdr = buf_in.readline()
                if not hdr or hdr in (b"\r\n", b"\n"):
                    break
            body = buf_in.read(length)
        else:
            body = stripped
        try:
            msg = json.loads(body.decode("utf-8"))
        except Exception:
            continue
        resp = _handle_rpc(msg)
        if resp is not None:
            payload = json.dumps(resp).encode("utf-8")
            buf_out.write((f"Content-Length: {len(payload)}\r\n\r\n".encode("ascii") + payload) if use_cl else (payload + b"\n"))
            buf_out.flush()


def _run_self_test() -> Dict[str, Any]:
    agents = list_paper_agents()
    assert agents["n_paper_agents"] == 7
    dot1l = search_gene_across_all_papers("DOT1L")
    assert "multimer-interface-metaregression" in dot1l["hits_by_paper"]
    assert "spatial-metaregression" in dot1l["hits_by_paper"]
    pcsk5 = search_gene_across_all_papers("PCSK5")
    assert "mechanistic-spatial-metaregression" in pcsk5["hits_by_paper"]
    assert "spatial-metaregression" in pcsk5["hits_by_paper"]
    ptpn11 = search_gene_across_all_papers("PTPN11")
    assert "mechanistic-spatial-metaregression" in ptpn11["hits_by_paper"]
    assert "height-bayesian-metaregression" in ptpn11["hits_by_paper"]
    scn1a = search_gene_across_all_papers("SCN1A")
    assert "bayesian-betabinom-metaregression" in scn1a["hits_by_paper"]
    atp2a2 = search_gene_across_all_papers("ATP2A2")
    assert "bipex-bayesian-metaregression" in atp2a2["hits_by_paper"]
    apoe = search_gene_across_all_papers("APOE")
    assert "polygenic-risk-atlas" in apoe["hits_by_paper"]
    return {
        "server": SERVER_NAME,
        "status": "PASSED",
        "checks": {
            "n_paper_agents": agents["n_paper_agents"],
            "dot1l_papers": list(dot1l["hits_by_paper"].keys()),
            "pcsk5_papers": list(pcsk5["hits_by_paper"].keys()),
            "ptpn11_papers": list(ptpn11["hits_by_paper"].keys()),
            "scn1a_papers": list(scn1a["hits_by_paper"].keys()),
            "atp2a2_papers": list(atp2a2["hits_by_paper"].keys()),
            "apoe_prs_traits": apoe["hits_by_paper"]["polygenic-risk-atlas"]["n_prs_traits_with_variant_driver"],
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Unified Rivas Lab Paper2Agent MCP server (all 7 agentic AI websites).")
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--describe", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        print(json.dumps(_run_self_test(), indent=2))
        return
    if args.describe:
        print(json.dumps({
            "server": SERVER_NAME,
            "version": SERVER_VERSION,
            "tools": [_tool_descriptor(n, fn) for n, fn in TOOLS.items()],
            "resources": list(RESOURCES.keys()),
            "prompts": list(PROMPTS.keys()),
        }, indent=2))
        return
    _run_stdio_loop()


if __name__ == "__main__":
    main()
