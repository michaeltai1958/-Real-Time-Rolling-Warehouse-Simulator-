html_content = """<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>實戰滾倉模擬練習器 V4 (32標的 + TP/SL + EMA20/SMA20 + 日夜雙模式)</title>
  <style>
    :root {
      --bg: #000000;
      --panel: #0d1117;
      --panel-2: #161b22;
      --border: #262c36;
      --text: #ffffff;
      --muted: #9ba3af;
      --green: #00c853;
      --green-bg: rgba(0, 200, 83, 0.14);
      --red: #ff3b30;
      --red-bg: rgba(255, 59, 48, 0.14);
      --yellow: #ffd60a;
      --blue: #2997ff;
      --chart-bg: #000000;
      --grid-line: #141923;
      --axis-text: #9ba3af;
      --hud-bg: rgba(13, 17, 23, 0.88);
    }

    body.light-mode {
      --bg: #f1f5f9;
      --panel: #ffffff;
      --panel-2: #f8fafc;
      --border: #cbd5e1;
      --text: #0f172a;
      --muted: #475569;
      --green: #00a846;
      --green-bg: rgba(0, 168, 70, 0.12);
      --red: #e53935;
      --red-bg: rgba(229, 57, 53, 0.12);
      --yellow: #d97706;
      --blue: #2563eb;
      --chart-bg: #ffffff;
      --grid-line: #e2e8f0;
      --axis-text: #475569;
      --hud-bg: rgba(255, 255, 255, 0.90);
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      background: var(--bg);
      color: var(--text);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Microsoft JhengHei", sans-serif;
      line-height: 1.55;
      padding: 14px;
      transition: background 0.2s, color 0.2s;
    }

    .container {
      max-width: 1520px;
      margin: 0 auto;
      display: flex;
      flex-direction: column;
      gap: 12px;
    }

    .topbar {
      background: var(--panel);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 12px 16px;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
    }
    .title-group h1 {
      font-size: 19px;
      font-weight: 700;
      letter-spacing: 0.3px;
    }
    .subtitle {
      font-size: 12.5px;
      color: var(--muted);
    }
    .badge {
      display: inline-block;
      padding: 2px 8px;
      border-radius: 4px;
      font-size: 12px;
      font-weight: 600;
      margin-left: 8px;
      background: var(--green-bg);
      color: var(--green);
      border: 1px solid rgba(0,200,83,0.4);
    }
    .badge.warn {
      background: rgba(255, 214, 10, 0.14);
      color: var(--yellow);
      border-color: rgba(255, 214, 10, 0.4);
    }

    .controls-row {
      display: flex;
      flex-wrap: wrap;
      gap: 7px;
      align-items: center;
    }

    button, select, input[type="number"] {
      background: var(--panel-2);
      color: var(--text);
      border: 1px solid var(--border);
      border-radius: 6px;
      padding: 6px 10px;
      font-size: 13px;
      transition: 0.15s;
    }
    button, select { cursor: pointer; }
    button:hover, select:hover, input[type="number"]:hover { border-color: #64748b; }
    button.active {
      background: var(--blue);
      border-color: var(--blue);
      color: #ffffff;
      font-weight: 600;
    }
    select.sym-select {
      border-color: var(--blue);
      font-weight: 700;
      min-width: 170px;
    }
    button.btn-long {
      background: #00c853;
      border-color: #00c853;
      color: #000000;
      font-weight: 700;
    }
    button.btn-long:hover { opacity: 0.9; }
    button.btn-short {
      background: #ff3b30;
      border-color: #ff3b30;
      color: #ffffff;
      font-weight: 700;
    }
    button.btn-short:hover { opacity: 0.9; }
    button.btn-roll {
      background: rgba(255, 214, 10, 0.16);
      border-color: var(--yellow);
      color: var(--yellow);
      font-weight: 600;
    }
    button.btn-roll:disabled {
      opacity: 0.35;
      cursor: not-allowed;
    }

    .metrics-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
      gap: 10px;
    }
    .metric-card {
      background: var(--panel);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 10px 14px;
    }
    .metric-label {
      font-size: 12px;
      color: var(--muted);
      margin-bottom: 3px;
    }
    .metric-val {
      font-size: 17px;
      font-weight: 700;
      font-variant-numeric: tabular-nums;
    }
    .pos-green { color: var(--green); }
    .pos-red { color: var(--red); }
    .pos-yellow { color: var(--yellow); }

    .workspace {
      display: grid;
      grid-template-columns: 1fr 375px;
      gap: 12px;
    }
    @media (max-width: 1100px) {
      .workspace { grid-template-columns: 1fr; }
    }

    .chart-box {
      background: var(--panel);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 12px;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }
    .chart-toolbar {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      font-size: 12.5px;
    }
    .ema-legend {
      display: flex;
      flex-wrap: wrap;
      gap: 12px;
      font-size: 12px;
      color: var(--text);
      align-items: center;
    }
    .canvas-wrap {
      position: relative;
      width: 100%;
      height: 550px;
      background: var(--chart-bg);
      border-radius: 6px;
      border: 1px solid var(--border);
      overflow: hidden;
      cursor: grab;
      user-select: none;
    }
    .canvas-wrap:active {
      cursor: grabbing;
    }
    canvas {
      display: block;
      width: 100%;
      height: 100%;
    }
    .chart-hint {
      font-size: 11.5px;
      color: var(--muted);
      display: flex;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 6px;
    }

    .side-panel {
      background: var(--panel);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 14px;
      display: flex;
      flex-direction: column;
      gap: 12px;
      max-height: 760px;
      overflow-y: auto;
    }
    .section-title {
      font-size: 13.5px;
      font-weight: 700;
      color: var(--text);
      border-bottom: 1px solid var(--border);
      padding-bottom: 5px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .form-group {
      display: flex;
      flex-direction: column;
      gap: 5px;
    }
    .form-label {
      display: flex;
      justify-content: space-between;
      font-size: 12.5px;
      color: var(--muted);
    }
    .btn-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 5px;
    }
    .btn-grid-2 {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 7px;
    }
    .btn-grid-3 {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 5px;
    }
    input[type="range"] {
      width: 100%;
      accent-color: var(--blue);
    }

    /* 策略選擇與側邊狀態卡片 */
    .strat-card {
      background: var(--panel-2);
      border: 1px solid var(--border);
      border-radius: 7px;
      padding: 9px 11px;
      font-size: 12.5px;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }
    .strat-status {
      font-weight: 700;
      font-size: 13px;
    }

    /* 止盈止損設定區 */
    .tpsl-row {
      display: grid;
      grid-template-columns: 52px 86px 1fr;
      gap: 6px;
      align-items: center;
    }
    .tpsl-tag {
      font-size: 12px;
      font-weight: 700;
      padding: 4px 6px;
      border-radius: 4px;
      text-align: center;
    }
    .tpsl-tag.tp { background: var(--green-bg); color: var(--green); }
    .tpsl-tag.sl { background: var(--red-bg); color: var(--red); }
    .tpsl-preview {
      font-size: 11.5px;
      color: var(--muted);
      display: flex;
      justify-content: space-between;
    }

    .log-box {
      background: var(--panel);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 12px 16px;
      overflow-x: auto;
    }
    table {
      width: 100%;
      border-collapse: collapse;
      margin-top: 6px;
      font-size: 12.5px;
    }
    th, td {
      text-align: left;
      padding: 7px 10px;
      border-bottom: 1px solid var(--border);
      font-variant-numeric: tabular-nums;
      white-space: nowrap;
    }
    th { color: var(--muted); font-weight: 600; }
  </style>
</head>
<body>
  <div class="container">
    <div class="topbar">
      <div class="title-group">
        <h1>
          <span id="pageTitleSym">₿ BTCUSDT</span> 實戰滾倉模擬練習器
          <span id="connBadge" class="badge">連線中...</span>
        </h1>
        <div class="subtitle" id="barTimeInfo">最新時間：-- ｜ 手續費 0.05% ｜ 維持保證金率 0.5%</div>
      </div>

      <div class="controls-row">
        <select id="symbolSelect" class="sym-select" onchange="onSelectSymbol()" title="選擇交易標的">
          <optgroup label="主流公鏈 & 大盤">
            <option value="BTCUSDT" selected>BTCUSDT (比特幣)</option>
            <option value="ETHUSDT">ETHUSDT (以太坊)</option>
            <option value="SOLUSDT">SOLUSDT (Solana)</option>
            <option value="BNBUSDT">BNBUSDT (BNB)</option>
            <option value="XRPUSDT">XRPUSDT (瑞波幣)</option>
            <option value="ADAUSDT">ADAUSDT (Cardano)</option>
            <option value="SUIUSDT">SUIUSDT (Sui)</option>
            <option value="BCHUSDT">BCHUSDT (比特幣現金)</option>
            <option value="LTCUSDT">LTCUSDT (萊特幣)</option>
            <option value="ETCUSDT">ETCUSDT (以太經典)</option>
            <option value="NEARUSDT">NEARUSDT (Near)</option>
            <option value="ZECUSDT">ZECUSDT (Zcash)</option>
          </optgroup>
          <optgroup label="AI / DeFi / Layer2">
            <option value="TAOUSDT">TAOUSDT (Bittensor)</option>
            <option value="WLDUSDT">WLDUSDT (Worldcoin)</option>
            <option value="AAVEUSDT">AAVEUSDT (Aave)</option>
            <option value="UNIUSDT">UNIUSDT (Uniswap)</option>
            <option value="LINKUSDT">LINKUSDT (Chainlink)</option>
            <option value="ENAUSDT">ENAUSDT (Ethena)</option>
            <option value="LDOUSDT">LDOUSDT (Lido DAO)</option>
            <option value="OPUSDT">OPUSDT (Optimism)</option>
            <option value="ASTERUSDT">ASTERUSDT (Aster)</option>
            <option value="MYXUSDT">MYXUSDT (MYX)</option>
          </optgroup>
          <optgroup label="迷因幣 (Meme)">
            <option value="DOGEUSDT">DOGEUSDT (狗狗幣)</option>
            <option value="WIFUSDT">WIFUSDT (dogwifhat)</option>
            <option value="FLOKIUSDT">FLOKIUSDT (FLOKI)</option>
            <option value="TURBOUSDT">TURBOUSDT (Turbo)</option>
            <option value="POLUSUSDT">POLUSUSDT (Polus)</option>
          </optgroup>
          <optgroup label="黃金 & 代幣化美股">
            <option value="XAUTUSDT">XAUTUSDT (泰達黃金)</option>
            <option value="PAXGUSDT">PAXGUSDT (PAX 黃金)</option>
            <option value="NVDAXUSDT">NVDAXUSDT (輝達代幣股)</option>
            <option value="INTCXUSDT">INTCXUSDT (英特爾代幣股)</option>
            <option value="BMNRXUSDT">BMNRXUSDT (BMNRX 代幣股)</option>
          </optgroup>
        </select>

        <button id="modeLiveBtn" class="active" onclick="switchMode('live')">即時盤面模擬</button>
        <button id="modeReplayBtn" onclick="switchMode('replay')">近期 K 線步進回放</button>

        <select id="tfSelect" onchange="changeTimeframe()">
          <option value="15m" selected>15m</option>
          <option value="30m">30m</option>
          <option value="1h">1h</option>
          <option value="4h">4h</option>
          <option value="6h">6h</option>
        </select>

        <button id="themeToggleBtn" onclick="toggleTheme()" title="切換白天/黑夜盤面">☀️ 白天模式</button>
        <button onclick="resetView()" title="恢復自動縮放與最新K線位置">重置視角</button>
        <button onclick="resetAccount()">重置帳戶 ($10,000)</button>
      </div>
    </div>

    <div class="metrics-grid">
      <div class="metric-card">
        <div class="metric-label" id="mPriceLabel">當前 BTC 價格</div>
        <div class="metric-val" id="mPrice">--</div>
      </div>
      <div class="metric-card">
        <div class="metric-label">帳戶淨值 (Equity)</div>
        <div class="metric-val" id="mEquity">$10,000.00</div>
      </div>
      <div class="metric-card">
        <div class="metric-label">錢包餘額 / 可用保證金</div>
        <div class="metric-val" id="mBalance">$10,000 / $10,000</div>
      </div>
      <div class="metric-card">
        <div class="metric-label">浮動盈虧 (未實現)</div>
        <div class="metric-val" id="mPnl">$0.00 (0.00%)</div>
      </div>
      <div class="metric-card">
        <div class="metric-label" id="mPosLabel">持倉方向 / 規模 (BTC)</div>
        <div class="metric-val" id="mPos">空手</div>
      </div>
      <div class="metric-card">
        <div class="metric-label">持倉均價 / 預估強平價</div>
        <div class="metric-val" id="mAvgLiq">-- / --</div>
      </div>
    </div>

    <div class="workspace">
      <div class="chart-box">
        <div class="chart-toolbar">
          <div class="ema-legend">
            <span><strong style="color:#ff3b30;">━</strong> EMA 20</span>
            <span><strong style="color:#2997ff;">━</strong> SMA 20</span>
            <span id="legendStratTag" style="display:none;color:var(--yellow);font-weight:600;">● 盤面策略圖層已開啟</span>
            <span><strong style="color:#ffd60a;">---</strong> 均價</span>
            <span><strong style="color:#00c853;">---</strong> 止盈 TP</span>
            <span><strong style="color:#ff3b30;">---</strong> 止損 SL / 強平</span>
          </div>

          <div class="controls-row">
            <button onclick="zoomHorizontal(-1)" title="放大 K 線">＋放大</button>
            <button onclick="zoomHorizontal(1)" title="縮小 K 線">－縮小</button>
            <div class="controls-row" id="replayControls" style="display:none;">
              <button id="playPauseBtn" onclick="togglePlay()">▶ 自動播放</button>
              <button onclick="stepForward()">+1 步進</button>
              <select id="speedSelect" onchange="updatePlayInterval()">
                <option value="1200">慢速 (1.2s)</option>
                <option value="600" selected>中速 (0.6s)</option>
                <option value="250">快速 (0.25s)</option>
              </select>
              <span id="replayProgress" style="font-size:12px;color:var(--muted);">進度: --/--</span>
            </div>
          </div>
        </div>

        <div class="canvas-wrap" id="canvasWrap">
          <canvas id="klineCanvas"></canvas>
        </div>

        <div class="chart-hint">
          <span>操作提示：滑鼠滾輪＝左右縮放 K 線 ｜ 按住左鍵拖曳＝上下左右自由移動盤面 ｜ 右側價格軸上下拖曳＝調整垂直高低比例 ｜ 雙擊畫面＝重置視角</span>
          <span id="viewStatusLabel">視角：自動貼齊最新 K 線</span>
        </div>
      </div>

      <div class="side-panel">
        <div class="section-title">
          <span>策略輔助（側邊常駐・點擊才上圖）</span>
        </div>
        <div class="strat-card">
          <select id="strategySelect" onchange="onSelectStrategy()">
            <option value="NONE" selected>不選策略（純淨盤面）</option>
            <option value="EMA_DIR">策略 1：EMA 20 / SMA 20 均線方向</option>
            <option value="POI">策略 2：POI 供需訂單塊（點擊顯示）</option>
            <option value="ICT_SMC">策略 3：ICT + SMC（流動性掃蕩與結構轉變）</option>
          </select>
          <div class="strat-status" id="stratStatusText">目前未啟用策略圖層，盤面保持純淨。</div>
          <div style="font-size:12px;color:var(--muted);" id="stratDetailText">
            選擇任一策略後，對應的訊號標記或區域才會繪製到左側 K 線圖上。
          </div>
        </div>

        <div class="section-title">1. 首單開倉設定</div>
        <div class="form-group">
          <div class="form-label">
            <span>槓桿倍數</span>
            <strong id="levLabel" class="pos-yellow">5x</strong>
          </div>
          <input type="range" id="levRange" min="1" max="50" value="5" oninput="updateLevLabel()" />
          <div class="btn-grid">
            <button onclick="setLev(3)">3x</button>
            <button onclick="setLev(5)">5x</button>
            <button onclick="setLev(10)">10x</button>
            <button onclick="setLev(20)">20x</button>
          </div>
        </div>

        <div class="form-group">
          <div class="form-label">
            <span>開倉保證金比例 (佔可用餘額)</span>
            <strong id="marginPctLabel">25%</strong>
          </div>
          <div class="btn-grid" id="marginPctBtns">
            <button onclick="setMarginPct(10, this)">10%</button>
            <button class="active" onclick="setMarginPct(25, this)">25%</button>
            <button onclick="setMarginPct(50, this)">50%</button>
            <button onclick="setMarginPct(100, this)">100%</button>
          </div>
        </div>

        <div class="btn-grid-2">
          <button class="btn-long" onclick="openPosition('LONG')">開多 (Long)</button>
          <button class="btn-short" onclick="openPosition('SHORT')">開空 (Short)</button>
        </div>

        <div class="section-title">
          <span>2. 止盈 (TP) 與止損 (SL)</span>
          <button style="padding:2px 7px;font-size:11.5px;" onclick="clearTpSlInputs()">清除</button>
        </div>
        <div class="form-group">
          <div class="tpsl-row">
            <span class="tpsl-tag tp">止盈 TP</span>
            <select id="tpMode" onchange="onTpSlInputChange()">
              <option value="NONE">不設止盈</option>
              <option value="PRICE">指定價格</option>
              <option value="PCT">保證金 %</option>
              <option value="AMT">獲利金額 $</option>
            </select>
            <input type="number" id="tpValue" step="any" placeholder="輸入數值" oninput="onTpSlInputChange()" />
          </div>
          <div class="tpsl-preview">
            <span id="tpPreviewText">預估止盈觸發價：--</span>
            <span id="tpEstPnlText" class="pos-green">--</span>
          </div>

          <div class="tpsl-row" style="margin-top:4px;">
            <span class="tpsl-tag sl">止損 SL</span>
            <select id="slMode" onchange="onTpSlInputChange()">
              <option value="NONE">不設止損</option>
              <option value="PRICE">指定價格</option>
              <option value="PCT">保證金 %</option>
              <option value="AMT">虧損金額 $</option>
            </select>
            <input type="number" id="slValue" step="any" placeholder="輸入數值" oninput="onTpSlInputChange()" />
          </div>
          <div class="tpsl-preview">
            <span id="slPreviewText">預估止損觸發價：--</span>
            <span id="slEstPnlText" class="pos-red">--</span>
          </div>

          <button id="applyTpSlBtn" style="margin-top:4px;" onclick="applyTpSlToPosition()">套用 TP / SL 到目前持倉</button>
        </div>

        <div class="section-title">3. 浮盈滾倉加碼 (同方向)</div>
        <div class="btn-grid-3">
          <button id="roll25" class="btn-roll" disabled onclick="rollPosition(0.25)">滾倉 25%</button>
          <button id="roll50" class="btn-roll" disabled onclick="rollPosition(0.50)">滾倉 50%</button>
          <button id="roll100" class="btn-roll" disabled onclick="rollPosition(1.00)">滾倉 100%</button>
        </div>

        <div class="section-title">4. 倉位管理</div>
        <div class="btn-grid-2">
          <button onclick="closeHalf()">平倉 50% 鎖利</button>
          <button class="btn-short" onclick="closeAll('手動全部平倉')">全部平倉</button>
        </div>
      </div>
    </div>

    <div class="log-box">
      <div class="section-title">交易與滾倉紀錄</div>
      <table>
        <thead>
          <tr>
            <th>時間</th>
            <th>幣種</th>
            <th>動作</th>
            <th>方向</th>
            <th>成交價</th>
            <th>變動數量</th>
            <th>動用保證金</th>
            <th>手續費</th>
            <th>已實現盈虧</th>
          </tr>
        </thead>
        <tbody id="tradeLogBody"></tbody>
      </table>
    </div>
  </div>

  <script>
    const INITIAL_BALANCE = 10000;
    const TAKER_FEE = 0.0005;
    const MAINT_MARGIN = 0.005;

    const SYMBOL_META = {
      BTCUSDT:   { coin: 'BTC',   icon: '₿', fallbackPrice: 92000,   step: 650,     decimals: 1, qtyDec: 4 },
      ETHUSDT:   { coin: 'ETH',   icon: 'Ξ', fallbackPrice: 3150,    step: 45,      decimals: 2, qtyDec: 4 },
      SOLUSDT:   { coin: 'SOL',   icon: '◎', fallbackPrice: 185,     step: 6,       decimals: 2, qtyDec: 3 },
      BNBUSDT:   { coin: 'BNB',   icon: '❖', fallbackPrice: 640,     step: 10,      decimals: 2, qtyDec: 3 },
      XRPUSDT:   { coin: 'XRP',   icon: '✕', fallbackPrice: 2.35,    step: 0.08,    decimals: 4, qtyDec: 1 },
      ADAUSDT:   { coin: 'ADA',   icon: '₳', fallbackPrice: 0.88,    step: 0.03,    decimals: 4, qtyDec: 1 },
      SUIUSDT:   { coin: 'SUI',   icon: '💧', fallbackPrice: 3.60,   step: 0.15,    decimals: 4, qtyDec: 1 },
      BCHUSDT:   { coin: 'BCH',   icon: '฿', fallbackPrice: 460,     step: 12,      decimals: 2, qtyDec: 3 },
      LTCUSDT:   { coin: 'LTC',   icon: 'Ł', fallbackPrice: 105,     step: 3.5,     decimals: 2, qtyDec: 3 },
      ETCUSDT:   { coin: 'ETC',   icon: '⟠', fallbackPrice: 28.5,    step: 1.1,     decimals: 3, qtyDec: 2 },
      NEARUSDT:  { coin: 'NEAR',  icon: 'Ⓝ', fallbackPrice: 5.40,    step: 0.25,    decimals: 3, qtyDec: 2 },
      ZECUSDT:   { coin: 'ZEC',   icon: 'ⓩ', fallbackPrice: 52.0,    step: 2.2,     decimals: 2, qtyDec: 3 },
      TAOUSDT:   { coin: 'TAO',   icon: 'τ', fallbackPrice: 480,     step: 18,      decimals: 2, qtyDec: 3 },
      WLDUSDT:   { coin: 'WLD',   icon: '🌐', fallbackPrice: 2.40,   step: 0.12,    decimals: 4, qtyDec: 1 },
      AAVEUSDT:  { coin: 'AAVE',  icon: '👻', fallbackPrice: 260,    step: 9,       decimals: 2, qtyDec: 3 },
      UNIUSDT:   { coin: 'UNI',   icon: '🦄', fallbackPrice: 13.5,   step: 0.6,     decimals: 3, qtyDec: 2 },
      LINKUSDT:  { coin: 'LINK',  icon: '⬡', fallbackPrice: 21.0,    step: 0.8,     decimals: 3, qtyDec: 2 },
      ENAUSDT:   { coin: 'ENA',   icon: 'ⓔ', fallbackPrice: 0.92,    step: 0.04,    decimals: 4, qtyDec: 1 },
      LDOUSDT:   { coin: 'LDO',   icon: '🌊', fallbackPrice: 1.85,   step: 0.08,    decimals: 4, qtyDec: 1 },
      OPUSDT:    { coin: 'OP',    icon: '🔴', fallbackPrice: 1.95,   step: 0.08,    decimals: 4, qtyDec: 1 },
      ASTERUSDT: { coin: 'ASTER', icon: '✦', fallbackPrice: 0.12,    step: 0.006,   decimals: 5, qtyDec: 0 },
      MYXUSDT:   { coin: 'MYX',   icon: '◈', fallbackPrice: 0.18,    step: 0.01,    decimals: 5, qtyDec: 0 },
      DOGEUSDT:  { coin: 'DOGE',  icon: 'Ð', fallbackPrice: 0.34,    step: 0.015,   decimals: 5, qtyDec: 0 },
      WIFUSDT:   { coin: 'WIF',   icon: '🐶', fallbackPrice: 2.15,   step: 0.12,    decimals: 4, qtyDec: 1 },
      FLOKIUSDT: { coin: 'FLOKI', icon: '⚔', fallbackPrice: 0.00018, step: 0.00001, decimals: 7, qtyDec: 0 },
      TURBOUSDT: { coin: 'TURBO', icon: '🐸', fallbackPrice: 0.0085,  step: 0.0004,  decimals: 6, qtyDec: 0 },
      POLUSUSDT: { coin: 'POLUS', icon: '✦', fallbackPrice: 0.045,   step: 0.002,   decimals: 5, qtyDec: 0 },
      XAUTUSDT:  { coin: 'XAUT',  icon: '🥇', fallbackPrice: 2680,   step: 18,      decimals: 2, qtyDec: 4 },
      PAXGUSDT:  { coin: 'PAXG',  icon: '🪙', fallbackPrice: 2685,   step: 18,      decimals: 2, qtyDec: 4 },
      NVDAXUSDT: { coin: 'NVDAX', icon: '📈', fallbackPrice: 142.0,  step: 3.5,     decimals: 2, qtyDec: 3 },
      INTCXUSDT: { coin: 'INTCX', icon: '💻', fallbackPrice: 24.5,   step: 0.8,     decimals: 2, qtyDec: 2 },
      BMNRXUSDT: { coin: 'BMNRX', icon: '📊', fallbackPrice: 18.0,   step: 0.9,     decimals: 2, qtyDec: 2 }
    };

    let state = {
      symbol: 'BTCUSDT',
      mode: 'live',
      timeframe: '15m',
      theme: 'dark',
      activeStrategy: 'NONE', // NONE | EMA_DIR | POI | ICT_SMC
      leverage: 5,
      marginPct: 25,
      balance: INITIAL_BALANCE,
      posSide: null,
      posSymbol: null,
      posQty: 0,
      entryPrice: 0,
      usedMargin: 0,
      tpPrice: null,
      slPrice: null,
      currentPrice: 0,
      currentBarTime: '--',
      allCandles: [],
      visibleCandles: [],
      replayIndex: 140,
      isPlaying: false,
      playTimer: null,
      liveTimer: null,
      hoverX: null,
      hoverY: null,
      // 盤面平移與縮放視窗狀態
      viewCount: 95,      // 畫面顯示幾根 K 線
      panOffsetBars: 0,   // 往歷史左移幾根 K 線 (0 = 貼齊最新)
      yZoom: 1.0,         // 垂直縮放倍率 (>1 放大細節, <1 縮小看更寬)
      yPanPrice: 0,       // 垂直價格平移偏移量
      isDragging: false,
      dragMode: 'PAN',    // 'PAN' | 'Y_SCALE'
      dragStartX: 0,
      dragStartY: 0,
      dragStartPanBars: 0,
      dragStartYPan: 0,
      dragStartYZoom: 1.0
    };

    const canvas = document.getElementById('klineCanvas');
    const ctx = canvas.getContext('2d');
    const wrap = document.getElementById('canvasWrap');

    function getMeta(sym = state.symbol) {
      return SYMBOL_META[sym] || { coin: sym.replace('USDT', ''), icon: '◈', fallbackPrice: 100, step: 2, decimals: 3, qtyDec: 2 };
    }

    function fmtPrice(p, sym = state.symbol) {
      if (p === null || p === undefined || isNaN(p)) return '--';
      const dec = getMeta(sym).decimals;
      return Number(p).toLocaleString('en-US', { minimumFractionDigits: dec, maximumFractionDigits: dec });
    }

    function fmtQty(q, sym = state.symbol) {
      const dec = getMeta(sym).qtyDec;
      return Number(q).toFixed(dec);
    }

    function cssVar(name) {
      return getComputedStyle(document.body).getPropertyValue(name).trim();
    }

    function toggleTheme() {
      state.theme = state.theme === 'dark' ? 'light' : 'dark';
      document.body.classList.toggle('light-mode', state.theme === 'light');
      document.getElementById('themeToggleBtn').textContent =
        state.theme === 'dark' ? '☀️ 白天模式' : '🌙 黑夜模式';
      drawChart();
    }

    function resetView() {
      state.viewCount = 95;
      state.panOffsetBars = 0;
      state.yZoom = 1.0;
      state.yPanPrice = 0;
      updateViewStatusLabel();
      drawChart();
    }

    function updateViewStatusLabel() {
      const el = document.getElementById('viewStatusLabel');
      if (state.panOffsetBars === 0 && state.yPanPrice === 0 && Math.abs(state.yZoom - 1) < 0.02) {
        el.textContent = '視角：自動貼齊最新 K 線';
      } else {
        el.textContent = `視角：顯示 ${state.viewCount} 根 ｜ 歷史偏移 ${state.panOffsetBars} 根 ｜ 垂直縮放 ${state.yZoom.toFixed(2)}x`;
      }
    }

    function zoomHorizontal(dir) {
      // dir < 0 放大 (減少根數), dir > 0 縮小 (增加根數)
      const factor = dir < 0 ? 0.82 : 1.22;
      const maxBars = Math.max(30, state.visibleCandles.length);
      state.viewCount = Math.round(Math.min(maxBars, Math.max(20, state.viewCount * factor)));
      state.panOffsetBars = Math.min(Math.max(0, state.visibleCandles.length - state.viewCount), state.panOffsetBars);
      updateViewStatusLabel();
      drawChart();
    }

    function resizeCanvas() {
      const rect = wrap.getBoundingClientRect();
      const dpr = window.devicePixelRatio || 1;
      canvas.width = rect.width * dpr;
      canvas.height = rect.height * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      drawChart();
    }
    window.addEventListener('resize', resizeCanvas);

    // ========= 盤面滑鼠互動：滾輪縮放、拖曳上下左右平移、右側價格軸縮放 =========
    canvas.addEventListener('wheel', e => {
      e.preventDefault();
      zoomHorizontal(e.deltaY > 0 ? 1 : -1);
    }, { passive: false });

    canvas.addEventListener('mousedown', e => {
      const rect = canvas.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;
      state.isDragging = true;
      state.dragStartX = x;
      state.dragStartY = y;
      state.dragStartPanBars = state.panOffsetBars;
      state.dragStartYPan = state.yPanPrice;
      state.dragStartYZoom = state.yZoom;
      // 點在右側價格軸區域 -> 垂直縮放模式
      state.dragMode = (x > rect.width - 96) ? 'Y_SCALE' : 'PAN';
    });

    window.addEventListener('mousemove', e => {
      const rect = canvas.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;

      if (x >= 0 && x <= rect.width && y >= 0 && y <= rect.height) {
        state.hoverX = x;
        state.hoverY = y;
      } else {
        state.hoverX = null;
        state.hoverY = null;
      }

      if (state.isDragging) {
        const dx = x - state.dragStartX;
        const dy = y - state.dragStartY;
        const plotW = Math.max(100, rect.width - 110);
        const plotH = Math.max(100, rect.height - 56);

        if (state.dragMode === 'Y_SCALE') {
          const scaleDelta = 1 + (dy / plotH) * 1.8;
          state.yZoom = Math.min(4.0, Math.max(0.3, state.dragStartYZoom * scaleDelta));
        } else {
          // 水平平移
          const barsPerPx = state.viewCount / plotW;
          const deltaBars = Math.round(dx * barsPerPx);
          const maxOffset = Math.max(0, state.visibleCandles.length - state.viewCount);
          state.panOffsetBars = Math.min(maxOffset, Math.max(0, state.dragStartPanBars + deltaBars));

          // 垂直平移（依目前視窗價差比例移動）
          const span = getLastPriceSpan();
          if (span > 0) {
            state.yPanPrice = state.dragStartYPan + (dy / plotH) * span;
          }
        }
        updateViewStatusLabel();
      }

      drawChart();
    });

    window.addEventListener('mouseup', () => {
      state.isDragging = false;
    });

    canvas.addEventListener('dblclick', () => {
      resetView();
    });

    canvas.addEventListener('mouseleave', () => {
      if (!state.isDragging) {
        state.hoverX = null;
        state.hoverY = null;
        drawChart();
      }
    });

    let lastComputedSpan = 100;
    function getLastPriceSpan() { return lastComputedSpan; }

    // ========= 指標計算：EMA 20 與 SMA 20 =========
    function calcEMAArray(candles, period = 20) {
      const k = 2 / (period + 1);
      let ema = null;
      return candles.map(c => {
        ema = ema === null ? c.close : c.close * k + ema * (1 - k);
        return ema;
      });
    }

    function calcSMAArray(candles, period = 20) {
      const res = [];
      let sum = 0;
      for (let i = 0; i < candles.length; i++) {
        sum += candles[i].close;
        if (i >= period) sum -= candles[i - period].close;
        const denom = Math.min(i + 1, period);
        res.push(sum / denom);
      }
      return res;
    }

    function formatTime(unixSec) {
      const d = new Date(unixSec * 1000);
      const pad = n => String(n).padStart(2, '0');
      return `${d.getMonth() + 1}/${pad(d.getDate())} ${pad(d.getHours())}:${pad(d.getMinutes())}`;
    }

    // ========= 三大策略分析（僅在點選該策略時才畫上盤面） =========
    function analyzeStrategies(candles, ema20, sma20) {
      const len = candles.length;
      if (len < 15) return null;
      const last = candles[len - 1];
      const e20 = ema20[len - 1];
      const s20 = sma20[len - 1];

      // 1) EMA 20 / SMA 20 均線方向與交叉訊號
      const emaSignals = [];
      for (let i = 1; i < len; i++) {
        const prevDiff = ema20[i - 1] - sma20[i - 1];
        const currDiff = ema20[i] - sma20[i];
        if (prevDiff <= 0 && currDiff > 0) {
          emaSignals.push({ idx: i, type: 'LONG', price: candles[i].low, label: 'EMA20金叉' });
        } else if (prevDiff >= 0 && currDiff < 0) {
          emaSignals.push({ idx: i, type: 'SHORT', price: candles[i].high, label: 'EMA20死叉' });
        }
      }
      const isBullTrend = last.close > e20 && e20 >= s20;
      const isBearTrend = last.close < e20 && e20 <= s20;

      // 2) POI 供需訂單塊（最多保留最近 2 個未失效區，避免重疊黏在一起）
      let sumBody = 0;
      for (let i = Math.max(0, len - 40); i < len; i++) {
        sumBody += Math.abs(candles[i].close - candles[i].open);
      }
      const avgBody = sumBody / Math.min(40, len);
      const poiZones = [];
      for (let i = 2; i < len - 3; i++) {
        const ob = candles[i];
        const c1 = candles[i + 1];
        const c2 = candles[i + 2];
        if (ob.close < ob.open && (c1.close - c1.open) > avgBody * 1.25 && c2.low > ob.high) {
          const top = Math.max(ob.open, ob.high);
          const bottom = ob.low;
          let broken = false;
          for (let j = i + 3; j < len; j++) if (candles[j].close < bottom) broken = true;
          if (!broken) poiZones.push({ type: 'BULL', startIndex: i, top, bottom });
        }
        if (ob.close > ob.open && (c1.open - c1.close) > avgBody * 1.25 && c2.high < ob.low) {
          const top = ob.high;
          const bottom = Math.min(ob.open, ob.low);
          let broken = false;
          for (let j = i + 3; j < len; j++) if (candles[j].close > top) broken = true;
          if (!broken) poiZones.push({ type: 'BEAR', startIndex: i, top, bottom });
        }
      }
      // 過濾重疊區間，只留不重疊且最靠近現價的最多 2 個
      const cleanPois = [];
      poiZones
        .sort((a, b) => Math.abs((a.top + a.bottom) / 2 - last.close) - Math.abs((b.top + b.bottom) / 2 - last.close))
        .forEach(z => {
          const overlap = cleanPois.some(p => !(z.bottom > p.top || z.top < p.bottom));
          if (!overlap && cleanPois.length < 2) cleanPois.push(z);
        });

      // 3) ICT + SMC (前高/前低流動性池 + MSS 結構轉變標記)
      const lookback = Math.min(35, len - 2);
      const slice = candles.slice(len - 1 - lookback, len - 1);
      let swingHigh = -Infinity, swingHighIdx = len - 2;
      let swingLow = Infinity, swingLowIdx = len - 2;
      slice.forEach((c, k) => {
        const realIdx = len - 1 - lookback + k;
        if (c.high > swingHigh) { swingHigh = c.high; swingHighIdx = realIdx; }
        if (c.low < swingLow) { swingLow = c.low; swingLowIdx = realIdx; }
      });
      const sweptHigh = last.high > swingHigh && last.close < swingHigh;
      const sweptLow = last.low < swingLow && last.close > swingLow;

      return {
        emaSignals: emaSignals.slice(-4),
        isBullTrend,
        isBearTrend,
        e20,
        s20,
        cleanPois,
        swingHigh,
        swingHighIdx,
        swingLow,
        swingLowIdx,
        sweptHigh,
        sweptLow
      };
    }

    function onSelectStrategy() {
      state.activeStrategy = document.getElementById('strategySelect').value;
      const tag = document.getElementById('legendStratTag');
      tag.style.display = state.activeStrategy === 'NONE' ? 'none' : 'inline';
      updateStrategySidebar();
      drawChart();
    }

    function updateStrategySidebar() {
      const statusEl = document.getElementById('stratStatusText');
      const detailEl = document.getElementById('stratDetailText');
      const strat = state.activeStrategy;

      if (strat === 'NONE') {
        statusEl.textContent = '目前未啟用策略圖層，盤面保持純淨。';
        statusEl.style.color = cssVar('--text');
        detailEl.textContent = '選擇任一策略後，對應的訊號標記或區域才會繪製到左側 K 線圖上。';
        return;
      }

      const all = state.visibleCandles;
      if (!all.length) return;
      const ema20All = calcEMAArray(all, 20);
      const sma20All = calcSMAArray(all, 20);
      const res = analyzeStrategies(all, ema20All, sma20All);
      if (!res) return;

      if (strat === 'EMA_DIR') {
        if (res.isBullTrend) {
          statusEl.textContent = '偏多結構：收盤價站上 EMA 20 且 EMA20 > SMA20';
          statusEl.style.color = cssVar('--green');
          detailEl.textContent = `EMA 20 (${fmtPrice(res.e20)}) 位於 SMA 20 (${fmtPrice(res.s20)}) 上方，盤面已標出近期均線交叉點。`;
        } else if (res.isBearTrend) {
          statusEl.textContent = '偏空結構：收盤價跌破 EMA 20 且 EMA20 < SMA 20';
          statusEl.style.color = cssVar('--red');
          detailEl.textContent = `EMA 20 (${fmtPrice(res.e20)}) 位於 SMA 20 (${fmtPrice(res.s20)}) 下方，盤面已標出近期均線交叉點。`;
        } else {
          statusEl.textContent = '均線糾結震盪：EMA 20 與 SMA 20 尚未拉開方向';
          statusEl.style.color = cssVar('--yellow');
          detailEl.textContent = `EMA 20 (${fmtPrice(res.e20)}) / SMA 20 (${fmtPrice(res.s20)})，建議等待收盤明確站穩或跌破再進場。`;
        }
      } else if (strat === 'POI') {
        statusEl.textContent = `已顯示最近 ${res.cleanPois.length} 個未失效 POI 供需區`;
        statusEl.style.color = cssVar('--blue');
        detailEl.textContent = res.cleanPois.length
          ? res.cleanPois.map(z => `${z.type === 'BULL' ? '看漲需求區' : '看跌供給區'}：${fmtPrice(z.bottom)} ~ ${fmtPrice(z.top)}`).join(' ｜ ')
          : '近期無明顯未回補的失衡訂單塊，切換回「不選策略」即可隱藏。';
      } else if (strat === 'ICT_SMC') {
        if (res.sweptLow) {
          statusEl.textContent = '偵測到掃蕩前低流動性 (Sweep Low) 收回，留意多頭 MSS';
          statusEl.style.color = cssVar('--green');
        } else if (res.sweptHigh) {
          statusEl.textContent = '偵測到掃蕩前高流動性 (Sweep High) 收回，留意空頭 MSS';
          statusEl.style.color = cssVar('--red');
        } else {
          statusEl.textContent = '觀察前高 BSL 與前低 SSL 流動性池';
          statusEl.style.color = cssVar('--yellow');
        }
        detailEl.textContent = `盤面已標出近期前高 (${fmtPrice(res.swingHigh)}) 與前低 (${fmtPrice(res.swingLow)}) 流動性水平線。`;
      }
    }

    // ========= 止盈 (TP) 與止損 (SL) 計算與觸發 =========
    function getEffectiveSide() {
      return state.posSide || 'LONG';
    }

    function getEffectiveBasePrice() {
      return (state.posSide && state.posSymbol === state.symbol && state.entryPrice > 0)
        ? state.entryPrice
        : state.currentPrice;
    }

    function getEffectiveQtyAndMargin() {
      if (state.posSide && state.posSymbol === state.symbol && state.posQty > 0) {
        return { qty: state.posQty, margin: state.usedMargin };
      }
      const avail = Math.max(0, state.balance - state.usedMargin);
      const margin = avail * (state.marginPct / 100);
      const qty = state.currentPrice > 0 ? (margin * state.leverage) / state.currentPrice : 0;
      return { qty, margin };
    }

    function computeTargetPrice(isTP) {
      const mode = document.getElementById(isTP ? 'tpMode' : 'slMode').value;
      const val = parseFloat(document.getElementById(isTP ? 'tpValue' : 'slValue').value);
      if (mode === 'NONE' || isNaN(val) || val <= 0) return null;

      const side = getEffectiveSide();
      const basePx = getEffectiveBasePrice();
      const { qty, margin } = getEffectiveQtyAndMargin();
      if (!basePx || basePx <= 0) return null;

      if (mode === 'PRICE') {
        return val;
      }

      let targetPnl = 0;
      if (mode === 'PCT') {
        targetPnl = margin * (val / 100);
      } else if (mode === 'AMT') {
        targetPnl = val;
      }
      if (qty <= 0) return null;

      const deltaPx = targetPnl / qty;
      if (isTP) {
        return side === 'LONG' ? basePx + deltaPx : Math.max(0.0000001, basePx - deltaPx);
      } else {
        return side === 'LONG' ? Math.max(0.0000001, basePx - deltaPx) : basePx + deltaPx;
      }
    }

    function onTpSlInputChange() {
      const tpPx = computeTargetPrice(true);
      const slPx = computeTargetPrice(false);
      const side = getEffectiveSide();
      const basePx = getEffectiveBasePrice();
      const { qty } = getEffectiveQtyAndMargin();

      const tpPrev = document.getElementById('tpPreviewText');
      const tpPnlEl = document.getElementById('tpEstPnlText');
      if (tpPx !== null && basePx > 0 && qty > 0) {
        const est = (side === 'LONG' ? (tpPx - basePx) : (basePx - tpPx)) * qty;
        tpPrev.textContent = `預估止盈觸發價：$${fmtPrice(tpPx)}`;
        tpPnlEl.textContent = `${est >= 0 ? '+' : ''}$${est.toFixed(2)}`;
      } else {
        tpPrev.textContent = '預估止盈觸發價：--';
        tpPnlEl.textContent = '--';
      }

      const slPrev = document.getElementById('slPreviewText');
      const slPnlEl = document.getElementById('slEstPnlText');
      if (slPx !== null && basePx > 0 && qty > 0) {
        const est = (side === 'LONG' ? (slPx - basePx) : (basePx - slPx)) * qty;
        slPrev.textContent = `預估止損觸發價：$${fmtPrice(slPx)}`;
        slPnlEl.textContent = `${est >= 0 ? '+' : ''}$${est.toFixed(2)}`;
      } else {
        slPrev.textContent = '預估止損觸發價：--';
        slPnlEl.textContent = '--';
      }
    }

    function applyTpSlToPosition() {
      const tpPx = computeTargetPrice(true);
      const slPx = computeTargetPrice(false);

      if (state.posSide && state.posSymbol === state.symbol) {
        if (tpPx !== null) {
          if ((state.posSide === 'LONG' && tpPx <= state.currentPrice) ||
              (state.posSide === 'SHORT' && tpPx >= state.currentPrice)) {
            alert('止盈價格必須優於目前現價（做多需高於現價、做空需低於現價）。');
            return;
          }
        }
        if (slPx !== null) {
          if ((state.posSide === 'LONG' && slPx >= state.currentPrice) ||
              (state.posSide === 'SHORT' && slPx <= state.currentPrice)) {
            alert('止損價格必須設在虧損方向（做多需低於現價、做空需高於現價）。');
            return;
          }
        }
      }

      state.tpPrice = tpPx;
      state.slPrice = slPx;
      drawChart();
      updateUI();
    }

    function clearTpSlInputs() {
      document.getElementById('tpMode').value = 'NONE';
      document.getElementById('tpValue').value = '';
      document.getElementById('slMode').value = 'NONE';
      document.getElementById('slValue').value = '';
      state.tpPrice = null;
      state.slPrice = null;
      onTpSlInputChange();
      drawChart();
    }

    // ========= 核心繪圖引擎（完全移除預設 POI 黏塊、支援上下左右拖曳縮放、EMA20 & SMA20 價格標籤） =========
    function drawChart() {
      const rect = wrap.getBoundingClientRect();
      const W = rect.width;
      const H = rect.height;
      ctx.clearRect(0, 0, W, H);

      const all = state.visibleCandles;
      if (!all || !all.length) return;

      const ema20All = calcEMAArray(all, 20);
      const sma20All = calcSMAArray(all, 20);

      const showCount = Math.min(state.viewCount, all.length);
      const maxOffset = Math.max(0, all.length - showCount);
      const offset = Math.min(maxOffset, Math.max(0, state.panOffsetBars));
      const endIdx = all.length - offset;
      const startIdx = Math.max(0, endIdx - showCount);

      const candles = all.slice(startIdx, endIdx);
      const ema20 = ema20All.slice(startIdx, endIdx);
      const sma20 = sma20All.slice(startIdx, endIdx);
      const stratRes = state.activeStrategy !== 'NONE'
        ? analyzeStrategies(candles, ema20, sma20)
        : null;

      const padL = 14, padR = 96, padT = 26, padB = 28;
      const plotW = W - padL - padR;
      const plotH = H - padT - padB;

      let minP = Infinity, maxP = -Infinity;
      candles.forEach((c, i) => {
        minP = Math.min(minP, c.low, ema20[i], sma20[i]);
        maxP = Math.max(maxP, c.high, ema20[i], sma20[i]);
      });

      const hasPosOnCurrentSym = state.posSide && state.posSymbol === state.symbol && state.entryPrice > 0;
      const liq = hasPosOnCurrentSym ? getLiquidationPrice() : null;

      if (hasPosOnCurrentSym) {
        minP = Math.min(minP, state.entryPrice);
        maxP = Math.max(maxP, state.entryPrice);
        if (state.tpPrice && state.tpPrice > minP * 0.7 && state.tpPrice < maxP * 1.3) {
          minP = Math.min(minP, state.tpPrice);
          maxP = Math.max(maxP, state.tpPrice);
        }
        if (state.slPrice && state.slPrice > minP * 0.7 && state.slPrice < maxP * 1.3) {
          minP = Math.min(minP, state.slPrice);
          maxP = Math.max(maxP, state.slPrice);
        }
        if (liq && liq > minP * 0.75 && liq < maxP * 1.25) {
          minP = Math.min(minP, liq);
          maxP = Math.max(maxP, liq);
        }
      }

      const rawRange = Math.max(1e-9, maxP - minP);
      const midP = (maxP + minP) / 2 + state.yPanPrice;
      const halfSpan = (rawRange * 1.14 * state.yZoom) / 2;
      minP = midP - halfSpan;
      maxP = midP + halfSpan;
      lastComputedSpan = maxP - minP;

      const priceToY = p => padT + ((maxP - p) / (maxP - minP)) * plotH;
      const yToPrice = y => maxP - ((y - padT) / plotH) * (maxP - minP);
      const stepX = plotW / candles.length;

      // 1) 網格線與右側價格刻度
      ctx.strokeStyle = cssVar('--grid-line');
      ctx.lineWidth = 1;
      ctx.fillStyle = cssVar('--axis-text');
      ctx.font = '11px monospace';
      ctx.textAlign = 'left';

      const gridRows = 6;
      for (let r = 0; r <= gridRows; r++) {
        const y = padT + (plotH / gridRows) * r;
        const p = yToPrice(y);
        ctx.beginPath();
        ctx.moveTo(padL, y);
        ctx.lineTo(W - padR, y);
        ctx.stroke();
        ctx.fillText(fmtPrice(p), W - padR + 6, y + 4);
      }

      // 底部時間刻度
      ctx.textAlign = 'center';
      const timeStep = Math.max(8, Math.floor(candles.length / 6));
      for (let i = 0; i < candles.length; i += timeStep) {
        const x = padL + i * stepX + stepX / 2;
        ctx.fillText(formatTime(candles[i].time), x, H - 8);
      }

      // 2) 若使用者主動點選策略，才將該策略圖層畫到盤面上
      if (stratRes && state.activeStrategy === 'POI') {
        stratRes.cleanPois.forEach(z => {
          const xStart = padL + z.startIndex * stepX;
          const xEnd = W - padR;
          const yTop = Math.max(padT, priceToY(z.top));
          const yBot = Math.min(H - padB, priceToY(z.bottom));
          if (yBot <= yTop) return;

          const isBull = z.type === 'BULL';
          ctx.fillStyle = isBull ? 'rgba(0, 200, 83, 0.14)' : 'rgba(255, 59, 48, 0.14)';
          ctx.strokeStyle = isBull ? 'rgba(0, 200, 83, 0.7)' : 'rgba(255, 59, 48, 0.7)';
          ctx.lineWidth = 1;
          ctx.fillRect(xStart, yTop, xEnd - xStart, yBot - yTop);
          ctx.strokeRect(xStart, yTop, xEnd - xStart, yBot - yTop);

          ctx.fillStyle = isBull ? '#00c853' : '#ff3b30';
          ctx.font = 'bold 10.5px monospace';
          ctx.textAlign = 'right';
          ctx.fillText(`${isBull ? '看漲POI' : '看跌POI'} (${fmtPrice(z.bottom)}-${fmtPrice(z.top)})`, xEnd - 6, yTop + 12);
        });
      }

      if (stratRes && state.activeStrategy === 'ICT_SMC') {
        // 畫出前高 BSL 與前低 SSL 流動性水平線
        function drawLiquidityLevel(idx, price, color, text) {
          if (price < minP || price > maxP) return;
          const x1 = padL + idx * stepX;
          const x2 = W - padR;
          const y = priceToY(price);
          ctx.save();
          ctx.strokeStyle = color;
          ctx.lineWidth = 1.3;
          ctx.setLineDash([4, 3]);
          ctx.beginPath();
          ctx.moveTo(x1, y);
          ctx.lineTo(x2, y);
          ctx.stroke();
          ctx.restore();

          ctx.fillStyle = color;
          ctx.font = 'bold 10.5px monospace';
          ctx.textAlign = 'left';
          ctx.fillText(`${text} $${fmtPrice(price)}`, x1 + 4, y - 4);
        }
        drawLiquidityLevel(stratRes.swingHighIdx, stratRes.swingHigh, '#ff3b30', 'BSL 前高流動性');
        drawLiquidityLevel(stratRes.swingLowIdx, stratRes.swingLow, '#00c853', 'SSL 前低流動性');
      }

      // 3) 繪製兩條均線：EMA 20 (紅) 與 SMA 20 (藍)
      function drawLine(arr, color, width = 1.7) {
        ctx.strokeStyle = color;
        ctx.lineWidth = width;
        ctx.beginPath();
        arr.forEach((v, i) => {
          const x = padL + i * stepX + stepX / 2;
          const y = priceToY(v);
          if (i === 0) ctx.moveTo(x, y);
          else ctx.lineTo(x, y);
        });
        ctx.stroke();
      }
      drawLine(sma20, '#2997ff', 1.65);
      drawLine(ema20, '#ff3b30', 1.75);

      // 4) 繪製 K 線（綠漲紅跌）
      const bodyW = Math.max(2.5, stepX * 0.64);
      candles.forEach((c, i) => {
        const xCenter = padL + i * stepX + stepX / 2;
        const isUp = c.close >= c.open;
        const color = isUp ? '#00c853' : '#ff3b30';

        ctx.strokeStyle = color;
        ctx.lineWidth = 1.15;
        ctx.beginPath();
        ctx.moveTo(xCenter, priceToY(c.high));
        ctx.lineTo(xCenter, priceToY(c.low));
        ctx.stroke();

        const yOpen = priceToY(c.open);
        const yClose = priceToY(c.close);
        const top = Math.min(yOpen, yClose);
        const h = Math.max(1.5, Math.abs(yClose - yOpen));
        ctx.fillStyle = color;
        ctx.fillRect(xCenter - bodyW / 2, top, bodyW, h);
      });

      // 若點選策略 1（EMA 方向），在盤面上標出交叉箭頭
      if (stratRes && state.activeStrategy === 'EMA_DIR') {
        stratRes.emaSignals.forEach(sig => {
          const x = padL + sig.idx * stepX + stepX / 2;
          const y = priceToY(sig.price) + (sig.type === 'LONG' ? 16 : -12);
          ctx.fillStyle = sig.type === 'LONG' ? '#00c853' : '#ff3b30';
          ctx.font = 'bold 11px sans-serif';
          ctx.textAlign = 'center';
          ctx.fillText(sig.type === 'LONG' ? '▲金叉' : '▼死叉', x, y);
        });
      }

      // 5) 右側價格標籤與水平線（現價、均價、止盈 TP、止損 SL、強平價 + EMA20 / SMA20 價格標籤）
      const usedLabelYs = [];
      function placeLabelY(rawY) {
        let y = Math.min(H - padB - 9, Math.max(padT + 9, rawY));
        for (let k = 0; k < 10; k++) {
          const collide = usedLabelYs.some(uy => Math.abs(uy - y) < 18);
          if (!collide) break;
          y += 18;
        }
        usedLabelYs.push(y);
        return y;
      }

      function drawRightAxisPill(price, bgColor, textColor = '#ffffff') {
        if (price < minP || price > maxP) return;
        const y = placeLabelY(priceToY(price));
        ctx.fillStyle = bgColor;
        ctx.fillRect(W - padR + 2, y - 8.5, padR - 4, 17);
        ctx.fillStyle = textColor;
        ctx.font = 'bold 11px monospace';
        ctx.textAlign = 'left';
        ctx.fillText(fmtPrice(price), W - padR + 5, y + 3.5);
      }

      function drawTagLine(price, color, label, textColor = '#ffffff') {
        if (!price || price < minP || price > maxP) return;
        const y = priceToY(price);
        ctx.save();
        ctx.strokeStyle = color;
        ctx.lineWidth = 1.4;
        ctx.setLineDash([5, 4]);
        ctx.beginPath();
        ctx.moveTo(padL, y);
        ctx.lineTo(W - padR, y);
        ctx.stroke();
        ctx.restore();

        drawRightAxisPill(price, color, textColor);
        ctx.fillStyle = color;
        ctx.font = 'bold 11px sans-serif';
        ctx.textAlign = 'left';
        ctx.fillText(label, padL + 6, y - 4);
      }

      const lastEma20 = ema20[ema20.length - 1];
      const lastSma20 = sma20[sma20.length - 1];

      // 現價與持倉相關線
      drawTagLine(state.currentPrice, '#2997ff', '現價');
      if (hasPosOnCurrentSym) {
        drawTagLine(state.entryPrice, '#ffd60a', `均價 (${state.posSide})`, '#000000');
        if (state.tpPrice) drawTagLine(state.tpPrice, '#00c853', '止盈 TP');
        if (state.slPrice) drawTagLine(state.slPrice, '#ff3b30', '止損 SL');
        if (liq && liq > 0) drawTagLine(liq, '#d946ef', '強平價');
      }

      // 如圖 2：右側價格軸顯示 EMA 20 (紅底白字) 與 SMA 20 (藍底白字) 價格標籤
      drawRightAxisPill(lastEma20, '#ff3b30', '#ffffff');
      drawRightAxisPill(lastSma20, '#2997ff', '#ffffff');

      // 6) 左上角盤面即時均線數值 HUD（如圖 2 TradingView 左上角顯示 EMA 20 / SMA 20 數值）
      const activeIdx = (state.hoverX !== null && state.hoverX >= padL && state.hoverX <= W - padR)
        ? Math.min(candles.length - 1, Math.max(0, Math.floor((state.hoverX - padL) / stepX)))
        : candles.length - 1;
      const hudCandle = candles[activeIdx];
      const hudEma = ema20[activeIdx];
      const hudSma = sma20[activeIdx];

      ctx.fillStyle = cssVar('--hud-bg');
      ctx.fillRect(padL + 4, padT + 2, 470, 42);
      ctx.font = '12px monospace';
      ctx.textAlign = 'left';
      ctx.fillStyle = cssVar('--text');
      ctx.fillText(
        `${formatTime(hudCandle.time)}  開:${fmtPrice(hudCandle.open)}  高:${fmtPrice(hudCandle.high)}  低:${fmtPrice(hudCandle.low)}  收:${fmtPrice(hudCandle.close)}`,
        padL + 10,
        padT + 18
      );
      ctx.fillStyle = '#ff3b30';
      ctx.fillText(`EMA 20: ${fmtPrice(hudEma)}`, padL + 10, padT + 36);
      ctx.fillStyle = '#2997ff';
      ctx.fillText(`SMA 20: ${fmtPrice(hudSma)}`, padL + 175, padT + 36);

      // 7) 滑鼠十字準星
      if (state.hoverX !== null && state.hoverY !== null &&
          state.hoverX >= padL && state.hoverX <= W - padR &&
          state.hoverY >= padT && state.hoverY <= H - padB) {
        ctx.save();
        ctx.strokeStyle = state.theme === 'dark' ? 'rgba(255,255,255,0.32)' : 'rgba(15,23,42,0.28)';
        ctx.setLineDash([3, 3]);
        ctx.beginPath();
        ctx.moveTo(state.hoverX, padT);
        ctx.lineTo(state.hoverX, H - padB);
        ctx.moveTo(padL, state.hoverY);
        ctx.lineTo(W - padR, state.hoverY);
        ctx.stroke();
        ctx.restore();
      }
    }

    function mapBybitInterval(tf) {
      const m = { '15m': '15', '30m': '30', '1h': '60', '4h': '240', '6h': '360' };
      return m[tf] || '15';
    }

    async function fetchKlines(sym, tf, limit = 350) {
      const badge = document.getElementById('connBadge');

      const binanceUrls = [
        `https://fapi.binance.com/fapi/v1/klines?symbol=${sym}&interval=${tf}&limit=${limit}`,
        `https://api.binance.com/api/v3/klines?symbol=${sym}&interval=${tf}&limit=${limit}`
      ];
      for (const url of binanceUrls) {
        try {
          const res = await fetch(url);
          if (!res.ok) continue;
          const raw = await res.json();
          if (Array.isArray(raw) && raw.length > 10) {
            badge.textContent = `已連線即時盤面 (${sym})`;
            badge.className = 'badge';
            return raw.map(k => ({
              time: Math.floor(k[0] / 1000),
              open: parseFloat(k[1]),
              high: parseFloat(k[2]),
              low: parseFloat(k[3]),
              close: parseFloat(k[4])
            }));
          }
        } catch (e) {}
      }

      try {
        const bybitTf = mapBybitInterval(tf);
        const bybitRes = await fetch(`https://api.bybit.com/v5/market/kline?category=linear&symbol=${sym}&interval=${bybitTf}&limit=${limit}`);
        if (bybitRes.ok) {
          const j = await bybitRes.json();
          const list = j?.result?.list;
          if (Array.isArray(list) && list.length > 10) {
            badge.textContent = `已連線 Bybit 盤面 (${sym})`;
            badge.className = 'badge';
            return list.reverse().map(k => ({
              time: Math.floor(parseInt(k[0], 10) / 1000),
              open: parseFloat(k[1]),
              high: parseFloat(k[2]),
              low: parseFloat(k[3]),
              close: parseFloat(k[4])
            }));
          }
        }
      } catch (e) {}

      badge.textContent = `模擬行情模式 (${sym})`;
      badge.className = 'badge warn';
      return generateFallbackCandles(sym, limit);
    }

    function generateFallbackCandles(sym, count) {
      const meta = getMeta(sym);
      const now = Math.floor(Date.now() / 1000);
      const step = 900;
      let price = meta.fallbackPrice;
      const list = [];
      for (let i = count; i > 0; i--) {
        const t = now - i * step;
        const change = (Math.random() - 0.49) * meta.step;
        const open = price;
        const close = Math.max(meta.fallbackPrice * 0.05, open + change);
        const high = Math.max(open, close) + Math.random() * meta.step * 0.45;
        const low = Math.max(meta.fallbackPrice * 0.02, Math.min(open, close) - Math.random() * meta.step * 0.45);
        list.push({ time: t, open, high, low, close });
        price = close;
      }
      return list;
    }

    async function fetchLiveTicker(sym) {
      try {
        const res = await fetch(`https://fapi.binance.com/fapi/v1/ticker/price?symbol=${sym}`);
        if (res.ok) {
          const data = await res.json();
          if (data?.price) return parseFloat(data.price);
        }
      } catch (e) {}

      try {
        const res2 = await fetch(`https://api.binance.com/api/v3/ticker/price?symbol=${sym}`);
        if (res2.ok) {
          const data2 = await res2.json();
          if (data2?.price) return parseFloat(data2.price);
        }
      } catch (e) {}

      return null;
    }

    async function loadMarketData() {
      stopTimers();
      const meta = getMeta();
      document.getElementById('pageTitleSym').textContent = `${meta.icon} ${state.symbol}`;
      document.getElementById('mPriceLabel').textContent = `當前 ${meta.coin} 價格`;
      document.getElementById('mPosLabel').textContent = `持倉方向 / 規模 (${state.posSymbol ? getMeta(state.posSymbol).coin : meta.coin})`;

      const candles = await fetchKlines(state.symbol, state.timeframe, 350);
      state.allCandles = candles;
      resetView();

      if (state.mode === 'live') {
        renderCandles(candles);
        startLiveLoop();
      } else {
        state.replayIndex = Math.min(140, candles.length - 1);
        renderCandles(candles.slice(0, state.replayIndex + 1));
        updateReplayProgress();
      }
    }

    function renderCandles(candles) {
      if (!candles.length) return;
      state.visibleCandles = candles;
      const last = candles[candles.length - 1];
      onPriceTick(last.close, formatTime(last.time));
      updateStrategySidebar();
      drawChart();
    }

    function startLiveLoop() {
      const symAtStart = state.symbol;
      const meta = getMeta(symAtStart);
      state.liveTimer = setInterval(async () => {
        if (state.mode !== 'live' || state.symbol !== symAtStart || !state.allCandles.length) return;
        const livePrice = await fetchLiveTicker(symAtStart);
        const last = state.allCandles[state.allCandles.length - 1];
        const jitter = (Math.random() - 0.5) * meta.step * 0.08;
        const nextPrice = livePrice ?? Math.max(meta.fallbackPrice * 0.02, last.close + jitter);

        last.close = nextPrice;
        last.high = Math.max(last.high, nextPrice);
        last.low = Math.min(last.low, nextPrice);

        onPriceTick(nextPrice, formatTime(Math.floor(Date.now() / 1000)) + ' (即時)');
        updateStrategySidebar();
        drawChart();
      }, 2500);
    }

    function onSelectSymbol() {
      const sel = document.getElementById('symbolSelect');
      const sym = sel.value;
      if (state.posSide && state.posSymbol && state.posSymbol !== sym) {
        const curCoin = getMeta(state.posSymbol).coin;
        const nextCoin = getMeta(sym).coin;
        if (!confirm(`目前仍有 ${curCoin} 持倉未平倉，切換到 ${nextCoin} 後圖表均價/止盈止損線只會顯示在 ${curCoin} 頁面。確定切換嗎？`)) {
          sel.value = state.symbol;
          return;
        }
      }
      state.symbol = sym;
      loadMarketData();
    }

    function switchMode(mode) {
      state.mode = mode;
      document.getElementById('modeLiveBtn').classList.toggle('active', mode === 'live');
      document.getElementById('modeReplayBtn').classList.toggle('active', mode === 'replay');
      document.getElementById('replayControls').style.display = mode === 'replay' ? 'flex' : 'none';
      loadMarketData();
    }

    function changeTimeframe() {
      state.timeframe = document.getElementById('tfSelect').value;
      loadMarketData();
    }

    function togglePlay() {
      state.isPlaying = !state.isPlaying;
      document.getElementById('playPauseBtn').textContent = state.isPlaying ? '⏸ 暫停' : '▶ 自動播放';
      if (state.isPlaying) {
        updatePlayInterval();
      } else {
        clearInterval(state.playTimer);
      }
    }

    function updatePlayInterval() {
      clearInterval(state.playTimer);
      if (!state.isPlaying) return;
      const ms = parseInt(document.getElementById('speedSelect').value, 10);
      state.playTimer = setInterval(() => {
        if (!stepForward()) {
          state.isPlaying = false;
          document.getElementById('playPauseBtn').textContent = '▶ 自動播放';
          clearInterval(state.playTimer);
        }
      }, ms);
    }

    function stepForward() {
      if (state.mode !== 'replay') return false;
      if (state.replayIndex >= state.allCandles.length - 1) return false;
      state.replayIndex++;
      const slice = state.allCandles.slice(0, state.replayIndex + 1);
      renderCandles(slice);
      updateReplayProgress();
      return true;
    }

    function updateReplayProgress() {
      document.getElementById('replayProgress').textContent =
        `進度: ${state.replayIndex + 1} / ${state.allCandles.length}`;
    }

    function stopTimers() {
      clearInterval(state.liveTimer);
      clearInterval(state.playTimer);
      state.isPlaying = false;
      document.getElementById('playPauseBtn').textContent = '▶ 自動播放';
    }

    function getMarkPriceForPos() {
      if (!state.posSide || !state.posSymbol) return state.currentPrice;
      if (state.posSymbol === state.symbol) return state.currentPrice;
      return state.entryPrice || state.currentPrice;
    }

    function getUnrealizedPnl() {
      if (!state.posSide || state.posQty <= 0) return 0;
      const px = getMarkPriceForPos();
      const diff = state.posSide === 'LONG'
        ? (px - state.entryPrice)
        : (state.entryPrice - px);
      return diff * state.posQty;
    }

    function getLiquidationPrice() {
      if (!state.posSide || state.posQty <= 0) return null;
      if (state.posSide === 'LONG') {
        const liq = state.entryPrice - (state.usedMargin / state.posQty) + state.entryPrice * MAINT_MARGIN;
        return Math.max(0, liq);
      } else {
        const liq = state.entryPrice + (state.usedMargin / state.posQty) - state.entryPrice * MAINT_MARGIN;
        return Math.max(0, liq);
      }
    }

    function onPriceTick(price, timeStr) {
      state.currentPrice = price;
      state.currentBarTime = timeStr;
      document.getElementById('barTimeInfo').textContent =
        `最新時間：${timeStr} ｜ 手續費 0.05% ｜ 維持保證金率 0.5%`;

      onTpSlInputChange();

      // 檢查當前持倉是否觸發止盈 TP、止損 SL 或強平
      if (state.posSide && state.posSymbol === state.symbol) {
        if (state.tpPrice !== null) {
          if ((state.posSide === 'LONG' && price >= state.tpPrice) ||
              (state.posSide === 'SHORT' && price <= state.tpPrice)) {
            closeAll(`觸發止盈 TP ($${fmtPrice(state.tpPrice)})`);
            return;
          }
        }
        if (state.slPrice !== null) {
          if ((state.posSide === 'LONG' && price <= state.slPrice) ||
              (state.posSide === 'SHORT' && price >= state.slPrice)) {
            closeAll(`觸發止損 SL ($${fmtPrice(state.slPrice)})`);
            return;
          }
        }

        const liq = getLiquidationPrice();
        if (liq !== null) {
          if ((state.posSide === 'LONG' && price <= liq) ||
              (state.posSide === 'SHORT' && price >= liq)) {
            liquidatePosition(liq);
            return;
          }
        }
      }

      updateUI();
    }

    function openPosition(side) {
      if (!state.currentPrice) return;
      if (state.posSide && state.posSymbol && state.posSymbol !== state.symbol) {
        alert(`目前已有 ${getMeta(state.posSymbol).coin} 持倉，請先平倉後再切換幣種開倉。`);
        return;
      }
      if (state.posSide && state.posSide !== side) {
        alert('目前已有反向持倉，請先平倉後再反向開倉。');
        return;
      }

      const avail = state.balance - state.usedMargin;
      const marginToUse = avail * (state.marginPct / 100);
      if (marginToUse < 10) {
        alert('可用保證金不足（低於 $10）。');
        return;
      }

      const notional = marginToUse * state.leverage;
      const fee = notional * TAKER_FEE;
      const netMargin = marginToUse - fee;
      const addQty = (netMargin * state.leverage) / state.currentPrice;

      if (!state.posSide) {
        state.posSide = side;
        state.posSymbol = state.symbol;
        state.posQty = addQty;
        state.entryPrice = state.currentPrice;
        state.usedMargin = netMargin;
      } else {
        const totalCost = state.entryPrice * state.posQty + state.currentPrice * addQty;
        state.posQty += addQty;
        state.entryPrice = totalCost / state.posQty;
        state.usedMargin += netMargin;
      }

      state.balance -= fee;

      // 若開倉前已先輸入止盈/止損設定，自動依新均價與新數量換算套用
      const tpPx = computeTargetPrice(true);
      const slPx = computeTargetPrice(false);
      state.tpPrice = tpPx;
      state.slPrice = slPx;

      addLog('首單/加倉', side, state.currentPrice, addQty, netMargin, fee, 0);
      onTpSlInputChange();
      updateUI();
      drawChart();
    }

    function rollPosition(ratio) {
      const upnl = getUnrealizedPnl();
      if (!state.posSide || upnl <= 1) {
        alert('需有正浮盈才能執行滾倉加碼。');
        return;
      }
      if (state.posSymbol !== state.symbol) {
        alert(`請先切換回 ${getMeta(state.posSymbol).coin} 再執行滾倉加碼。`);
        return;
      }

      const profitMargin = upnl * ratio;
      const notional = profitMargin * state.leverage;
      const fee = notional * TAKER_FEE;
      const netMargin = profitMargin - fee;
      if (netMargin <= 0) return;

      const addQty = (netMargin * state.leverage) / state.currentPrice;
      const totalCost = state.entryPrice * state.posQty + state.currentPrice * addQty;

      state.posQty += addQty;
      state.entryPrice = totalCost / state.posQty;
      state.usedMargin += netMargin;
      state.balance -= fee;

      // 若止盈/止損是用 % 或 金額 模式，滾倉後自動依新均價與新保證金重算觸發價
      const tpMode = document.getElementById('tpMode').value;
      const slMode = document.getElementById('slMode').value;
      if (tpMode === 'PCT' || tpMode === 'AMT') state.tpPrice = computeTargetPrice(true);
      if (slMode === 'PCT' || slMode === 'AMT') state.slPrice = computeTargetPrice(false);

      addLog(`滾倉 (${Math.round(ratio * 100)}%浮盈)`, state.posSide, state.currentPrice, addQty, netMargin, fee, 0);
      onTpSlInputChange();
      updateUI();
      drawChart();
    }

    function closeHalf() {
      if (!state.posSide || state.posQty <= 0) return;
      const px = getMarkPriceForPos();
      const closeQty = state.posQty * 0.5;
      const upnl = getUnrealizedPnl() * 0.5;
      const fee = (closeQty * px) * TAKER_FEE;
      const realized = upnl - fee;

      state.balance += realized;
      state.usedMargin *= 0.5;
      state.posQty -= closeQty;

      addLog('減倉 50%', state.posSide, px, -closeQty, -state.usedMargin, fee, realized);
      onTpSlInputChange();
      updateUI();
      drawChart();
    }

    function closeAll(reason = '全部平倉') {
      if (!state.posSide || state.posQty <= 0) return;
      const px = getMarkPriceForPos();
      const upnl = getUnrealizedPnl();
      const fee = (state.posQty * px) * TAKER_FEE;
      const realized = upnl - fee;

      state.balance = Math.max(0, state.balance + realized);
      addLog(reason, state.posSide, px, -state.posQty, -state.usedMargin, fee, realized);

      state.posSide = null;
      state.posSymbol = null;
      state.posQty = 0;
      state.entryPrice = 0;
      state.usedMargin = 0;
      state.tpPrice = null;
      state.slPrice = null;
      onTpSlInputChange();
      updateUI();
      drawChart();
    }

    function liquidatePosition(liqPrice) {
      const loss = -state.usedMargin;
      state.balance = Math.max(0, state.balance + loss);
      addLog('觸發強平 (爆倉)', state.posSide, liqPrice, -state.posQty, -state.usedMargin, 0, loss);

      state.posSide = null;
      state.posSymbol = null;
      state.posQty = 0;
      state.entryPrice = 0;
      state.usedMargin = 0;
      state.tpPrice = null;
      state.slPrice = null;
      onTpSlInputChange();
      updateUI();
      drawChart();
      alert(`價格觸及強平價 $${fmtPrice(liqPrice)}，倉位已遭強制平倉！`);
    }

    function resetAccount() {
      state.balance = INITIAL_BALANCE;
      state.posSide = null;
      state.posSymbol = null;
      state.posQty = 0;
      state.entryPrice = 0;
      state.usedMargin = 0;
      state.tpPrice = null;
      state.slPrice = null;
      document.getElementById('tradeLogBody').innerHTML = '';
      onTpSlInputChange();
      updateUI();
      drawChart();
    }

    function updateUI() {
      const meta = getMeta();
      const upnl = getUnrealizedPnl();
      const equity = state.balance + upnl;
      const avail = Math.max(0, state.balance - state.usedMargin);
      const liq = getLiquidationPrice();

      document.getElementById('mPrice').textContent = state.currentPrice
        ? `$${fmtPrice(state.currentPrice)}`
        : '--';

      document.getElementById('mEquity').textContent = `$${equity.toFixed(2)}`;
      document.getElementById('mBalance').textContent = `$${state.balance.toFixed(0)} / $${avail.toFixed(0)}`;

      const pnlEl = document.getElementById('mPnl');
      const roe = state.usedMargin > 0 ? (upnl / state.usedMargin) * 100 : 0;
      pnlEl.textContent = `${upnl >= 0 ? '+' : ''}$${upnl.toFixed(2)} (${roe >= 0 ? '+' : ''}${roe.toFixed(1)}%)`;
      pnlEl.className = 'metric-val ' + (upnl > 0 ? 'pos-green' : upnl < 0 ? 'pos-red' : '');

      const posEl = document.getElementById('mPos');
      if (state.posSide && state.posSymbol) {
        const pSym = state.posSymbol;
        const pCoin = getMeta(pSym).coin;
        document.getElementById('mPosLabel').textContent = `持倉方向 / 規模 (${pCoin})`;
        const sideText = state.posSide === 'LONG' ? '做多 LONG' : '做空 SHORT';
        posEl.textContent = `${sideText} ${fmtQty(state.posQty, pSym)} ${pCoin}`;
        posEl.className = 'metric-val ' + (state.posSide === 'LONG' ? 'pos-green' : 'pos-red');
      } else {
        document.getElementById('mPosLabel').textContent = `持倉方向 / 規模 (${meta.coin})`;
        posEl.textContent = '空手';
        posEl.className = 'metric-val';
      }

      if (state.posSide && state.posSymbol) {
        const pSym = state.posSymbol;
        document.getElementById('mAvgLiq').textContent =
          `$${fmtPrice(state.entryPrice, pSym)} / $${fmtPrice(liq, pSym)}`;
      } else {
        document.getElementById('mAvgLiq').textContent = '-- / --';
      }

      const canRoll = state.posSide !== null && state.posSymbol === state.symbol && upnl > 1;
      document.getElementById('roll25').disabled = !canRoll;
      document.getElementById('roll50').disabled = !canRoll;
      document.getElementById('roll100').disabled = !canRoll;
    }

    function addLog(action, side, price, qty, margin, fee, realized) {
      const sym = state.posSymbol || state.symbol;
      const coin = getMeta(sym).coin;
      const tbody = document.getElementById('tradeLogBody');
      const tr = document.createElement('tr');
      const pnlClass = realized > 0 ? 'pos-green' : realized < 0 ? 'pos-red' : '';
      tr.innerHTML = `
        <td>${state.currentBarTime}</td>
        <td><strong>${coin}</strong></td>
        <td>${action}</td>
        <td class="${side === 'LONG' ? 'pos-green' : 'pos-red'}">${side}</td>
        <td>$${fmtPrice(price, sym)}</td>
        <td>${qty >= 0 ? '+' : ''}${fmtQty(qty, sym)} ${coin}</td>
        <td>$${Math.abs(margin).toFixed(2)}</td>
        <td>$${fee.toFixed(2)}</td>
        <td class="${pnlClass}">${realized === 0 ? '--' : (realized > 0 ? '+' : '') + '$' + realized.toFixed(2)}</td>
      `;
      tbody.prepend(tr);
    }

    function updateLevLabel() {
      state.leverage = parseInt(document.getElementById('levRange').value, 10);
      document.getElementById('levLabel').textContent = `${state.leverage}x`;
      onTpSlInputChange();
    }

    function setLev(v) {
      document.getElementById('levRange').value = v;
      updateLevLabel();
    }

    function setMarginPct(pct, btn) {
      state.marginPct = pct;
      document.getElementById('marginPctLabel').textContent = `${pct}%`;
      document.querySelectorAll('#marginPctBtns button').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      onTpSlInputChange();
    }

    resizeCanvas();
    loadMarketData();
  </script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("Generated V4 index.html successfully")