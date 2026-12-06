#!/usr/bin/env python3
"""
Generate a self-contained, print-ready interactive HTML SEO Audit Report
from structured JSON data (supports both Live URL Audit and UI Mockup Image Audit).
"""

import argparse
import base64
import datetime
import html
import json
import mimetypes
import os
import sys


def esc(val):
    if val is None:
        return ""
    return html.escape(str(val))


def get_grade(score):
    if score >= 90:
        return "S", "Xuất sắc", "#059669"
    if score >= 80:
        return "A", "Tốt", "#10b981"
    if score >= 65:
        return "B", "Khá", "#d97706"
    if score >= 50:
        return "C", "Trung bình", "#ea580c"
    return "D", "Cần khắc phục gấp", "#dc2626"


def bar_color(pct):
    if pct >= 80:
        return "#10b981"
    if pct >= 60:
        return "#f59e0b"
    return "#ef4444"


def status_badge(status):
    s = (status or "").lower()
    if s == "pass":
        return '<span class="badge badge-pass">Đạt chuẩn</span>'
    if s == "warn":
        return '<span class="badge badge-warn">Cần cải thiện</span>'
    return '<span class="badge badge-fail">Lỗi cần sửa</span>'


def encode_image_base64(path):
    if not path or not os.path.isfile(path):
        return None
    mime, _ = mimetypes.guess_type(path)
    if not mime:
        mime = "image/png"
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def render_report(data):
    mode = data.get("mode", "url")
    is_design = mode in ("image", "design", "mockup")
    mode_label = "Đánh giá Giao diện Ảnh / Mockup (Pre-HTML SEO)" if is_design else "Đánh giá Website Trực tuyến (Live URL SEO)"
    target_name = data.get("target_name") or data.get("url") or "Website Audit"
    target_url = data.get("url", "")
    audited_at = data.get("audited_at") or datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
    summary = data.get("executive_summary", "")
    industry = data.get("detected_industry", "Tổng quát")

    pillars = data.get("pillars", [])
    total_score = 0
    total_max = 0
    count_pass = 0
    count_warn = 0
    count_fail = 0

    for p in pillars:
        items = p.get("criteria", [])
        p_score = sum(float(i.get("score", 0)) for i in items)
        p_max = sum(float(i.get("max_score", 0)) for i in items)
        p["_score"] = round(p_score, 1)
        p["_max"] = round(p_max, 1)
        total_score += p_score
        total_max += p_max
        for i in items:
            st = (i.get("status") or "").lower()
            if st == "pass":
                count_pass += 1
            elif st == "warn":
                count_warn += 1
            else:
                count_fail += 1

    final_score = round((total_score / total_max) * 100) if total_max > 0 else int(data.get("overall_score", 0))
    grade_letter, grade_text, grade_color = get_grade(final_score)

    # SVG circle math (r=54, circumference=339.29)
    circumference = 339.29
    dash_offset = round(circumference * (1 - final_score / 100.0), 2)

    # Preview image (for Design Mode or Hybrid)
    preview_b64 = encode_image_base64(data.get("preview_image_path", ""))
    preview_html = ""
    if preview_b64:
        preview_html = f"""
        <section class="card preview-card">
          <div class="section-header">
            <h2>Ảnh giao diện được đánh giá</h2>
            <span class="muted">Đối chiếu trực tiếp các nhận xét UX/UI & cấu trúc SEO bên dưới</span>
          </div>
          <div class="preview-box">
            <img src="{preview_b64}" alt="Website UI Mockup Preview" />
          </div>
        </section>
        """

    # Unlighthouse / Google Lighthouse real browser metrics (optional)
    lh = data.get("lighthouse")
    lighthouse_html = ""
    if isinstance(lh, dict) and lh.get("scores"):
        lh_scores = lh.get("scores", {})
        lh_cwv = lh.get("core_web_vitals", {})
        lh_pages = lh.get("pages", [])
        lh_failed = lh.get("top_failed_audits", [])
        lh_device = lh.get("device", "mobile")
        lh_engine = lh.get("engine", "Unlighthouse (Google Lighthouse)")
        lh_count = lh.get("pages_scanned", len(lh_pages) or 1)

        def lh_color(v):
            if v is None:
                return "#64748b"
            if v >= 90:
                return "#059669"
            if v >= 50:
                return "#d97706"
            return "#dc2626"

        def lh_ring(label, val):
            c = lh_color(val)
            num = "--" if val is None else str(int(val))
            r_circ = 213.6
            r_off = round(r_circ * (1 - (val or 0) / 100.0), 1)
            return f"""
            <div class="lh-gauge">
              <div class="lh-ring">
                <svg viewBox="0 0 80 80">
                  <circle class="lh-bg" cx="40" cy="40" r="34"></circle>
                  <circle class="lh-fg" cx="40" cy="40" r="34" style="stroke:{c}; stroke-dasharray:{r_circ}; stroke-dashoffset:{r_off};"></circle>
                </svg>
                <span class="lh-val" style="color:{c};">{num}</span>
              </div>
              <div class="lh-label">{esc(label)}</div>
            </div>
            """

        rings_html = "".join([
            lh_ring("Performance", lh_scores.get("performance")),
            lh_ring("Accessibility", lh_scores.get("accessibility")),
            lh_ring("Best Practices", lh_scores.get("best_practices")),
            lh_ring("Google SEO", lh_scores.get("seo")),
        ])

        cwv_items = [
            ("FCP (First Contentful Paint)", lh_cwv.get("fcp", "N/A")),
            ("LCP (Largest Contentful Paint)", lh_cwv.get("lcp", "N/A")),
            ("CLS (Cumulative Layout Shift)", lh_cwv.get("cls", "N/A")),
            ("TBT (Total Blocking Time)", lh_cwv.get("tbt", "N/A")),
            ("TTI / Speed Index", lh_cwv.get("tti") or lh_cwv.get("speed_index") or "N/A"),
        ]
        cwv_html = "".join(
            f'<div class="cwv-box"><div class="cwv-val">{esc(val)}</div><div class="cwv-lbl">{esc(lbl)}</div></div>'
            for lbl, val in cwv_items
        )

        failed_html = ""
        if lh_failed:
            li_items = "".join(f"<li>{esc(x)}</li>" for x in lh_failed[:8])
            failed_html = f"""
            <div class="lh-subblock">
              <h3>Các lỗi kỹ thuật Google Lighthouse phát hiện trực tiếp</h3>
              <ul class="lh-failed-list">{li_items}</ul>
            </div>
            """

        pages_html = ""
        if len(lh_pages) > 1:
            tr_items = "".join(
                f"<tr><td>{esc(pg.get('path', '/'))}</td>"
                f"<td style='color:{lh_color(pg.get('performance'))};font-weight:700'>{pg.get('performance', '--')}</td>"
                f"<td style='color:{lh_color(pg.get('accessibility'))};font-weight:700'>{pg.get('accessibility', '--')}</td>"
                f"<td style='color:{lh_color(pg.get('best_practices'))};font-weight:700'>{pg.get('best_practices', '--')}</td>"
                f"<td style='color:{lh_color(pg.get('seo'))};font-weight:700'>{pg.get('seo', '--')}</td></tr>"
                for pg in lh_pages[:15]
            )
            pages_html = f"""
            <div class="lh-subblock">
              <h3>Bảng điểm đa trang ({len(lh_pages)} routes quét bởi Unlighthouse)</h3>
              <table class="lh-table">
                <thead><tr><th>Đường dẫn</th><th>Performance</th><th>Accessibility</th><th>Best Practices</th><th>SEO</th></tr></thead>
                <tbody>{tr_items}</tbody>
              </table>
            </div>
            """

        lighthouse_html = f"""
        <section class="card lh-card">
          <div class="pillar-header" style="margin-bottom:14px;">
            <div>
              <h2>Điểm Google Lighthouse & Core Web Vitals Thực Tế</h2>
              <p class="muted">Đo bằng trình duyệt Chrome cục bộ qua <strong>{esc(lh_engine)}</strong> • Thiết bị: <strong>{esc(lh_device.upper())}</strong> • Số trang quét: <strong>{lh_count}</strong></p>
            </div>
            <div class="pillar-pill" style="border-color:#059669; color:#059669;">100% Local & Private</div>
          </div>
          <div class="lh-rings-grid">{rings_html}</div>
          <div class="cwv-grid">{cwv_html}</div>
          {failed_html}
          {pages_html}
        </section>
        """

    # Pillar overview bars
    pillar_bars_html = []
    for idx, p in enumerate(pillars, 1):
        pct = round((p["_score"] / p["_max"]) * 100) if p["_max"] > 0 else 0
        col = bar_color(pct)
        score_disp = f"{int(p['_score']) if p['_score'].is_integer() else p['_score']}/{int(p['_max']) if p['_max'].is_integer() else p['_max']}"
        pillar_bars_html.append(f"""
        <a href="#pillar-{idx}" class="pillar-bar-item">
          <div class="pillar-bar-top">
            <span class="pillar-bar-name">{idx}. {esc(p.get('name', ''))}</span>
            <span class="pillar-bar-score" style="color:{col}">{score_disp} ({pct}%)</span>
          </div>
          <div class="bar-track">
            <div class="bar-fill" style="width:{pct}%; background:{col};"></div>
          </div>
        </a>
        """)

    # Detailed pillar cards
    pillars_detail_html = []
    for idx, p in enumerate(pillars, 1):
        pct = round((p["_score"] / p["_max"]) * 100) if p["_max"] > 0 else 0
        col = bar_color(pct)
        score_disp = f"{int(p['_score']) if p['_score'].is_integer() else p['_score']}/{int(p['_max']) if p['_max'].is_integer() else p['_max']}"
        rows = []
        for item in p.get("criteria", []):
            st = (item.get("status") or "fail").lower()
            s_val = item.get("score", 0)
            m_val = item.get("max_score", 0)
            suggestion_box = ""
            if item.get("recommendation"):
                suggestion_box = f"""
                <div class="rec-box">
                  <div class="rec-title">Gợi ý điều chỉnh cụ thể</div>
                  <div class="rec-body">{esc(item.get('recommendation'))}</div>
                  {f'<pre class="code-example">{esc(item.get("example_fix"))}</pre>' if item.get("example_fix") else ''}
                </div>
                """
            rows.append(f"""
            <div class="criterion-item" data-status="{esc(st)}">
              <div class="criterion-head">
                <div class="criterion-title-wrap">
                  <span class="crit-code">{esc(item.get('code', ''))}</span>
                  <h3>{esc(item.get('name', ''))}</h3>
                </div>
                <div class="criterion-meta">
                  <span class="crit-score">{s_val}/{m_val} đ</span>
                  {status_badge(st)}
                </div>
              </div>
              <div class="criterion-body">
                <p><strong>Hiện trạng:</strong> {esc(item.get('finding', ''))}</p>
                {f'<p><strong>Phân tích & tác động:</strong> {esc(item.get("impact", ""))}</p>' if item.get("impact") else ''}
                {suggestion_box}
              </div>
            </div>
            """)

        pillars_detail_html.append(f"""
        <section class="card pillar-section" id="pillar-{idx}">
          <div class="pillar-header">
            <div>
              <h2>{idx}. {esc(p.get('name', ''))}</h2>
              {f'<p class="muted">{esc(p.get("summary", ""))}</p>' if p.get("summary") else ''}
            </div>
            <div class="pillar-pill" style="border-color:{col}; color:{col};">
              {score_disp} điểm ({pct}%)
            </div>
          </div>
          <div class="criteria-list">
            {''.join(rows)}
          </div>
        </section>
        """)

    # Roadmap section
    roadmap = data.get("roadmap", {})
    quick_wins = roadmap.get("quick_wins", [])
    medium_term = roadmap.get("medium_term", [])
    long_term = roadmap.get("long_term", [])

    def render_list(items):
        if not items:
            return '<li class="muted">Không có hạng mục bổ sung.</li>'
        return "".join(f"<li>{esc(x)}</li>" for x in items)

    # Dev Handoff Checklist (optional, great for Image Mockup mode)
    handoff = data.get("dev_handoff_checklist", [])
    handoff_html = ""
    if handoff:
        handoff_items = "".join(f'<li><span class="check-box">☐</span> {esc(x)}</li>' for x in handoff)
        handoff_html = f"""
        <section class="card handoff-card">
          <h2>Checklist Bàn Giao Lập Trình (Technical SEO Handoff)</h2>
          <p class="muted">Áp dụng danh sách này khi chuyển bản thiết kế sang mã HTML để đạt điểm tối đa ngay từ ngày ra mắt.</p>
          <ul class="checklist">{handoff_items}</ul>
        </section>
        """

    url_link_html = (
        f'<a href="{esc(target_url)}" target="_blank" rel="noopener" class="target-url">{esc(target_url)}</a>'
        if target_url else '<span class="target-url">Chưa xuất bản HTML (Chấm từ ảnh giao diện)</span>'
    )

    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Báo Cáo Chấm Điểm Website Chuẩn SEO — {esc(target_name)}</title>
  <style>
    :root {{
      --bg: #f8fafc;
      --surface: #ffffff;
      --text: #0f172a;
      --muted: #475569;
      --border: #e2e8f0;
      --primary: #1d4ed8;
      --pass: #059669;
      --pass-bg: #ecfdf5;
      --warn: #b45309;
      --warn-bg: #fffbeb;
      --fail: #dc2626;
      --fail-bg: #fef2f2;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.6;
    }}
    .container {{
      max-width: 1080px;
      margin: 0 auto;
      padding: 28px 20px 60px;
    }}
    .topbar {{
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 16px;
      flex-wrap: wrap;
      margin-bottom: 24px;
    }}
    .mode-badge {{
      display: inline-block;
      font-size: 12px;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      padding: 4px 10px;
      border-radius: 999px;
      background: #dbeafe;
      color: #1e40af;
      margin-bottom: 8px;
    }}
    h1 {{
      margin: 0 0 6px;
      font-size: 26px;
      line-height: 1.25;
      color: var(--text);
    }}
    .target-url {{
      color: var(--primary);
      font-size: 14px;
      word-break: break-all;
      text-decoration: none;
    }}
    .meta-line {{
      font-size: 13px;
      color: var(--muted);
      margin-top: 6px;
    }}
    .btn-print {{
      background: var(--text);
      color: #fff;
      border: none;
      padding: 10px 18px;
      border-radius: 10px;
      font-size: 14px;
      font-weight: 600;
      cursor: pointer;
    }}
    .btn-print:hover {{ opacity: 0.9; }}
    .card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 24px;
      margin-bottom: 20px;
      box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
    }}
    .hero-grid {{
      display: grid;
      grid-template-columns: 200px 1fr;
      gap: 28px;
      align-items: center;
    }}
    .gauge-wrap {{
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
    }}
    .gauge-svg {{ width: 140px; height: 140px; transform: rotate(-90deg); }}
    .gauge-bg {{ fill: none; stroke: #e2e8f0; stroke-width: 11; }}
    .gauge-fg {{ fill: none; stroke: {grade_color}; stroke-width: 11; stroke-linecap: round; stroke-dasharray: {circumference}; stroke-dashoffset: {dash_offset}; }}
    .gauge-center {{
      position: relative;
      width: 140px;
      height: 140px;
    }}
    .gauge-text {{
      position: absolute;
      inset: 0;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
    }}
    .gauge-score {{ font-size: 34px; font-weight: 800; color: {grade_color}; line-height: 1; }}
    .gauge-max {{ font-size: 12px; color: var(--muted); margin-top: 2px; }}
    .grade-pill {{
      margin-top: 10px;
      font-size: 13px;
      font-weight: 700;
      padding: 4px 12px;
      border-radius: 999px;
      background: {grade_color}18;
      color: {grade_color};
    }}
    .stats-row {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 12px;
      margin-top: 16px;
    }}
    .stat-box {{
      padding: 12px 14px;
      border-radius: 12px;
      border: 1px solid var(--border);
    }}
    .stat-box.pass {{ background: var(--pass-bg); border-color: #a7f3d0; }}
    .stat-box.warn {{ background: var(--warn-bg); border-color: #fde68a; }}
    .stat-box.fail {{ background: var(--fail-bg); border-color: #fecaca; }}
    .stat-num {{ font-size: 22px; font-weight: 800; line-height: 1.1; }}
    .stat-box.pass .stat-num {{ color: var(--pass); }}
    .stat-box.warn .stat-num {{ color: var(--warn); }}
    .stat-box.fail .stat-num {{ color: var(--fail); }}
    .stat-label {{ font-size: 12px; color: var(--muted); margin-top: 2px; }}
    .pillars-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
      gap: 14px;
      margin-top: 14px;
    }}
    .pillar-bar-item {{
      display: block;
      text-decoration: none;
      color: inherit;
      padding: 12px 14px;
      border-radius: 12px;
      border: 1px solid var(--border);
      transition: border-color 0.15s;
    }}
    .pillar-bar-item:hover {{ border-color: #94a3b8; }}
    .pillar-bar-top {{
      display: flex;
      justify-content: space-between;
      font-size: 13px;
      font-weight: 600;
      margin-bottom: 8px;
      gap: 8px;
    }}
    .bar-track {{
      height: 8px;
      background: #e2e8f0;
      border-radius: 999px;
      overflow: hidden;
    }}
    .bar-fill {{ height: 100%; border-radius: 999px; }}
    .filter-bar {{
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
      margin-bottom: 16px;
      align-items: center;
    }}
    .filter-btn {{
      border: 1px solid var(--border);
      background: #fff;
      padding: 7px 14px;
      border-radius: 999px;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
      color: var(--muted);
    }}
    .filter-btn.active {{
      background: var(--text);
      color: #fff;
      border-color: var(--text);
    }}
    .pillar-header {{
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 16px;
      flex-wrap: wrap;
      border-bottom: 1px solid var(--border);
      padding-bottom: 14px;
      margin-bottom: 16px;
    }}
    .pillar-header h2 {{ margin: 0 0 4px; font-size: 19px; }}
    .pillar-pill {{
      font-size: 13px;
      font-weight: 700;
      padding: 6px 12px;
      border-radius: 10px;
      border: 1.5px solid;
      white-space: nowrap;
    }}
    .criterion-item {{
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 16px;
      margin-bottom: 12px;
      background: #fcfcfd;
    }}
    .criterion-head {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
      margin-bottom: 10px;
    }}
    .criterion-title-wrap {{
      display: flex;
      align-items: center;
      gap: 10px;
    }}
    .crit-code {{
      font-size: 12px;
      font-weight: 700;
      background: #e2e8f0;
      color: #334155;
      padding: 2px 8px;
      border-radius: 6px;
    }}
    .criterion-title-wrap h3 {{ margin: 0; font-size: 15px; }}
    .criterion-meta {{ display: flex; align-items: center; gap: 10px; }}
    .crit-score {{ font-size: 13px; font-weight: 700; color: var(--text); }}
    .badge {{
      font-size: 12px;
      font-weight: 600;
      padding: 3px 10px;
      border-radius: 999px;
    }}
    .badge-pass {{ background: var(--pass-bg); color: var(--pass); }}
    .badge-warn {{ background: var(--warn-bg); color: var(--warn); }}
    .badge-fail {{ background: var(--fail-bg); color: var(--fail); }}
    .criterion-body p {{ margin: 6px 0; font-size: 14px; }}
    .rec-box {{
      margin-top: 10px;
      background: #eff6ff;
      border-left: 3px solid var(--primary);
      padding: 10px 14px;
      border-radius: 0 8px 8px 0;
      font-size: 13.5px;
    }}
    .rec-title {{ font-weight: 700; color: #1e3a8a; margin-bottom: 4px; }}
    .code-example {{
      margin: 8px 0 0;
      background: #0f172a;
      color: #e2e8f0;
      padding: 10px 12px;
      border-radius: 8px;
      font-size: 12.5px;
      overflow-x: auto;
      white-space: pre-wrap;
      word-break: break-word;
    }}
    .roadmap-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: 16px;
      margin-top: 14px;
    }}
    .roadmap-col {{
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 16px;
    }}
    .roadmap-col h3 {{ margin: 0 0 10px; font-size: 15px; }}
    .roadmap-col ul {{ margin: 0; padding-left: 18px; font-size: 14px; }}
    .roadmap-col li {{ margin-bottom: 6px; }}
    .col-high {{ border-top: 4px solid var(--fail); }}
    .col-med {{ border-top: 4px solid #f59e0b; }}
    .col-low {{ border-top: 4px solid var(--pass); }}
    .preview-box {{
      margin-top: 12px;
      text-align: center;
      background: #f1f5f9;
      padding: 12px;
      border-radius: 12px;
    }}
    .preview-box img {{
      max-width: 100%;
      max-height: 520px;
      border-radius: 8px;
      box-shadow: 0 4px 14px rgba(0,0,0,0.08);
    }}
    .checklist {{
      list-style: none;
      padding: 0;
      margin: 12px 0 0;
    }}
    .checklist li {{
      padding: 8px 0;
      border-bottom: 1px dashed var(--border);
      font-size: 14px;
    }}
    .check-box {{ color: var(--primary); font-weight: 700; margin-right: 6px; }}
    .lh-rings-grid {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 16px;
      margin-bottom: 18px;
    }}
    .lh-gauge {{
      display: flex;
      flex-direction: column;
      align-items: center;
      padding: 14px 10px;
      border: 1px solid var(--border);
      border-radius: 14px;
      background: #fcfcfd;
    }}
    .lh-ring {{
      position: relative;
      width: 82px;
      height: 82px;
    }}
    .lh-ring svg {{ width: 82px; height: 82px; transform: rotate(-90deg); }}
    .lh-bg {{ fill: none; stroke: #e2e8f0; stroke-width: 7; }}
    .lh-fg {{ fill: none; stroke-width: 7; stroke-linecap: round; }}
    .lh-val {{
      position: absolute;
      inset: 0;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 22px;
      font-weight: 800;
    }}
    .lh-label {{ font-size: 13px; font-weight: 700; margin-top: 8px; color: var(--text); }}
    .cwv-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(165px, 1fr));
      gap: 10px;
    }}
    .cwv-box {{
      padding: 12px;
      border-radius: 10px;
      background: #f8fafc;
      border: 1px solid var(--border);
      text-align: center;
    }}
    .cwv-val {{ font-size: 18px; font-weight: 800; color: var(--text); }}
    .cwv-lbl {{ font-size: 11.5px; color: var(--muted); margin-top: 3px; }}
    .lh-subblock {{ margin-top: 16px; padding-top: 14px; border-top: 1px dashed var(--border); }}
    .lh-subblock h3 {{ margin: 0 0 8px; font-size: 14.5px; }}
    .lh-failed-list {{ margin: 0; padding-left: 18px; font-size: 13.5px; color: #334155; }}
    .lh-failed-list li {{ margin-bottom: 4px; }}
    .lh-table {{ width: 100%; border-collapse: collapse; font-size: 13.5px; }}
    .lh-table th, .lh-table td {{ padding: 8px 10px; border-bottom: 1px solid var(--border); text-align: left; }}
    .lh-table th {{ background: #f1f5f9; font-weight: 700; }}
    .muted {{ color: var(--muted); font-size: 13.5px; margin: 0; }}
    .footer-note {{ text-align: center; font-size: 12.5px; color: var(--muted); margin-top: 28px; }}
    @media (max-width: 720px) {{
      .hero-grid {{ grid-template-columns: 1fr; }}
      .lh-rings-grid {{ grid-template-columns: repeat(2, 1fr); }}
    }}
    @media print {{
      body {{ background: #fff; }}
      .btn-print, .filter-bar {{ display: none !important; }}
      .card {{ box-shadow: none; break-inside: avoid; }}
      .criterion-item {{ break-inside: avoid; }}
    }}
  </style>
</head>
<body>
  <div class="container">
    <header class="topbar">
      <div>
        <div class="mode-badge">{esc(mode_label)}</div>
        <h1>Báo Cáo Chấm Điểm SEO: {esc(target_name)}</h1>
        <div>{url_link_html}</div>
        <div class="meta-line">Lĩnh vực nhận diện: <strong>{esc(industry)}</strong> &nbsp;•&nbsp; Ngày đánh giá: {esc(audited_at)}</div>
      </div>
      <button class="btn-print" onclick="window.print()">In / Lưu PDF</button>
    </header>

    <section class="card">
      <div class="hero-grid">
        <div class="gauge-wrap">
          <div class="gauge-center">
            <svg class="gauge-svg" viewBox="0 0 128 128">
              <circle class="gauge-bg" cx="64" cy="64" r="54"></circle>
              <circle class="gauge-fg" cx="64" cy="64" r="54"></circle>
            </svg>
            <div class="gauge-text">
              <div class="gauge-score">{final_score}</div>
              <div class="gauge-max">/ 100 điểm</div>
            </div>
          </div>
          <div class="grade-pill">Hạng {grade_letter} — {grade_text}</div>
        </div>
        <div>
          <h2 style="margin:0 0 8px; font-size:18px;">Nhận xét tổng quan</h2>
          <p style="margin:0; font-size:14.5px;">{esc(summary)}</p>
          <div class="stats-row">
            <div class="stat-box pass">
              <div class="stat-num">{count_pass}</div>
              <div class="stat-label">Tiêu chí đạt chuẩn</div>
            </div>
            <div class="stat-box warn">
              <div class="stat-num">{count_warn}</div>
              <div class="stat-label">Cần cải thiện</div>
            </div>
            <div class="stat-box fail">
              <div class="stat-num">{count_fail}</div>
              <div class="stat-label">Lỗi cần sửa ngay</div>
            </div>
          </div>
        </div>
      </div>

      <div class="pillars-grid">
        {''.join(pillar_bars_html)}
      </div>
    </section>

    {lighthouse_html}

    {preview_html}

    <div class="filter-bar">
      <span class="muted" style="margin-right:6px;">Lọc tiêu chí:</span>
      <button class="filter-btn active" onclick="filterCriteria('all', this)">Tất cả ({count_pass + count_warn + count_fail})</button>
      <button class="filter-btn" onclick="filterCriteria('fail', this)">Lỗi cần sửa ({count_fail})</button>
      <button class="filter-btn" onclick="filterCriteria('warn', this)">Cần cải thiện ({count_warn})</button>
      <button class="filter-btn" onclick="filterCriteria('pass', this)">Đạt chuẩn ({count_pass})</button>
    </div>

    {''.join(pillars_detail_html)}

    <section class="card">
      <h2 style="margin:0 0 4px; font-size:19px;">Lộ Trình Hành Động Ưu Tiên</h2>
      <p class="muted">Sắp xếp theo mức độ tác động đến thứ hạng Google và tỷ lệ chuyển đổi khách hàng.</p>
      <div class="roadmap-grid">
        <div class="roadmap-col col-high">
          <h3>1. Làm ngay (Quick Wins)</h3>
          <ul>{render_list(quick_wins)}</ul>
        </div>
        <div class="roadmap-col col-med">
          <h3>2. Trung hạn (1–2 tuần)</h3>
          <ul>{render_list(medium_term)}</ul>
        </div>
        <div class="roadmap-col col-low">
          <h3>3. Tối ưu nâng cao</h3>
          <ul>{render_list(long_term)}</ul>
        </div>
      </div>
    </section>

    {handoff_html}

    <div class="footer-note">
      Báo cáo được tạo tự động bởi công cụ <strong>Website SEO Auditor</strong> (Antigravity Skill).
    </div>
  </div>

  <script>
    function filterCriteria(status, btn) {{
      document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      document.querySelectorAll('.criterion-item').forEach(el => {{
        if (status === 'all' || el.dataset.status === status) {{
          el.style.display = 'block';
        }} else {{
          el.style.display = 'none';
        }}
      }});
    }}
  </script>
</body>
</html>
"""


def main():
    ap = argparse.ArgumentParser(description="Generate HTML SEO Audit Report from JSON.")
    ap.add_argument("--input", required=True, help="Path to structured audit JSON file")
    ap.add_argument("--output", required=True, help="Path to output HTML report")
    args = ap.parse_args()

    try:
        with open(args.input, "r", encoding="utf-8") as f:
            data = json.load(f)
        html_out = render_report(data)
        os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(html_out)
        print(f"OK: HTML SEO Report generated at {args.output}")
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
