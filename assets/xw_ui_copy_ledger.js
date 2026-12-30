// SPDX-License-Identifier: LicenseRef-XCSOA-Individual-Independent-Professional-Use-0.1.0
/*!
 * Xuanwu Declarative Human-Centric Microcopy Ledger (Open-Source Edition)
 * Decouples UI microcopy from DOM skeleton geometry and demotes raw engineering tokens
 * (ports, filenames, SQLite pragmas, internal FSM enums) into secondary diagnostic drawers.
 */
export const XW_UI_COPY_LEDGER = Object.freeze({
  common: Object.freeze({
    globalGuideBtn: '导览与词典',
    globalGuideTitle: '全站功能导览',
    ladderToggleBtn: '静伴 · 控制台',
    ladderRetractBtn: '收起面板',
    ladderTrackTitle: '20 首静伴配乐',
    ladderAmbBadge: '无缝自然声景',
    rung1Title: '配乐与音量',
    rung2Title: '自然声景',
    rung3Title: '本周工作周报',
    weeklyCabinOpenBtn: '预览周报',
    weeklyQuickExportBtn: '导出网页版',
    weeklyModalTitle: '本周工作周报预览',
    wrRehydrateBtn: '同步最新内容',
    rung4Title: '对话模型设置',
    rung4Tag: '本地静默就绪',
    apiKeyModalTitle: '模型密钥与连接',
    akProbeBtn: '检测连接状态',
    rung5Title: '工具与运行诊断',
    rung5Tag: '运行正常',
    rung5ReadonlyBadge: '只读保护中',
    ladderMcpOpenBtn: '工具与技能体检',
    mcpModalTitle: '工具与技能体检',
    mcpCopyTicketBtn: '复制诊断摘要',
    ladderFltOpenBtn: '异常记录与排障',
    fltModalTitle: '运行诊断与版本更新',
    rung6Title: '显示与更新',
    musicModalTitle: '配乐与自然声景',
    slotStatusBadge: '静息态',
    telemetryPillIdle: '轻移至任一花瓣，展开对应工作区',
    clipLiveBtn: '跟随指针实时互动',
    clip1Btn: '静息',
    clip2Btn: '轻拢',
    clip3Btn: '展开',
    clip4Btn: '复位',
    paperTexToggleBtn: '纸带：五线谱宣纸',
    sim908LoreBtn: '预览 09:08 记忆彩蛋',
    replayBootBtn: '重播启幕',
    stressTestBtn: '流畅度检测',
    refreshSnapshotBtn: '刷新最新数据'
  }),
  solo: Object.freeze({
    editionBadgeLabel: '个人版 · 简洁自用与风格',
    ladderOpenOnboardingBtn: '首次向导',
    obStep1Title: '第一步 · 连接模型',
    obStep2Title: '第二步 · 接入飞书',
    obStep3Title: '第三步 · 连接自检',
    obStep3CompletionNote: '四项检查通过后，会自动完成初始化并启用飞书助手。',
    updApplyBtn: '下载并安装更新',
    updApplyingStatus: '正在下载更新…',
    updRollbackBtn: '恢复上一版本'
  }),
  diagnosticMeta: Object.freeze({
    localEndpoints: '本地推理与向量端口：oMLX :8000 · LM Studio :1234',
    sqliteReadonlyPragma: '存储保护参数：mode=ro&immutable=1',
    soloInitMarker: '本地完成标记：onboarding_completed.json'
  })
});

export function xwResolveUiCopy(profile, key) {
  const bucket = XW_UI_COPY_LEDGER[profile] || XW_UI_COPY_LEDGER.common;
  return bucket[key] || XW_UI_COPY_LEDGER.common[key] || '';
}
