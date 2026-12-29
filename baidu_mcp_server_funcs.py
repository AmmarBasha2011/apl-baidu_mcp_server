"""مولّد تلقائياً — مكتبة baidu_mcp_server لـ APL.

مكتبة baidu_mcp_server للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية baidu_mcp_server، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BAIDU_MCP_SERVER_FUNCS = {
    "مكتبة_سيرفير_بيدو_سيرتشير": "baidu_mcp_server.server.BaiduSearcher",
    "مكتبة_سيرفير_بيدو_سيرتشير_بروسيس_نتيجة": "baidu_mcp_server.server.BaiduSearcher.process_result",
    "مكتبة_سيرفير_بيدو_سيرتشير_سيرتش": "baidu_mcp_server.server.BaiduSearcher.search",
    "مكتبة_سيرفير_بيدو_سيرتشير_سيرتش_فير": "baidu_mcp_server.server.BaiduSearcher.search_fire",
    "مكتبة_سيرفير_بيدو_سيرتشير_فورمات_ريسولتس_فور_لم": "baidu_mcp_server.server.BaiduSearcher.format_results_for_llm",
    "مكتبة_سيرفير_بيدو_سيرتشير_هاندل_يرورس": "baidu_mcp_server.server.BaiduSearcher.handle_errors",
    "مكتبة_سيرفير_سيرتش": "baidu_mcp_server.server.search",
    "مكتبة_سيرفير_سيرتش_نتيجة": "baidu_mcp_server.server.SearchResult",
    "مكتبة_سيرفير_معدل_ليميتير": "baidu_mcp_server.server.RateLimiter",
    "مكتبة_سيرفير_معدل_ليميتير_اكوير": "baidu_mcp_server.server.RateLimiter.acquire",
    "مكتبة_سيرفير_مين": "baidu_mcp_server.server.main",
    "مكتبة_سيرفير_ويب_كونتينت_فيتشير": "baidu_mcp_server.server.WebContentFetcher",
    "مكتبة_سيرفير_ويب_كونتينت_فيتشير_فيتش_اند_بارس": "baidu_mcp_server.server.WebContentFetcher.fetch_and_parse",
    "مكتبة_سيرفير_ويب_كونتينت_فيتشير_يكستراكت_كونتينت_فروم_هتمل": "baidu_mcp_server.server.WebContentFetcher.extract_content_from_html",
}

BAIDU_MCP_SERVER_CONSTS = {
    "مكتبة_سيرفير_بيدو_سيرتشير_BASE_URL": "baidu_mcp_server.server.BaiduSearcher.BASE_URL",
    "مكتبة_سيرفير_بيدو_سيرتشير_WEB_NOTE_نورمال": "baidu_mcp_server.server.BaiduSearcher.WEB_NOTE_NORMAL",
    "مكتبة_سيرفير_بيدو_سيرتشير_WEB_VIDEO_نورمال": "baidu_mcp_server.server.BaiduSearcher.WEB_VIDEO_NORMAL",
    "مكتبة_سيرفير_بيدو_سيرتشير_WEB_WENKU": "baidu_mcp_server.server.BaiduSearcher.WEB_WENKU",
    "مكتبة_سيرفير_بيدو_سيرتشير_WEB_كنوليدج": "baidu_mcp_server.server.BaiduSearcher.WEB_KNOWLEDGE",
    "مكتبة_سيرفير_بيدو_سيرتشير_WEB_نورمال": "baidu_mcp_server.server.BaiduSearcher.WEB_NORMAL",
    "مكتبة_سيرفير_بيدو_سيرتشير_هيديرس": "baidu_mcp_server.server.BaiduSearcher.HEADERS",
    "مكتبة_سيرفير_ويب_كونتينت_فيتشير_هيديرس": "baidu_mcp_server.server.WebContentFetcher.HEADERS",
}

IMPORT_MODULES = ['baidu_mcp_server', 'baidu_mcp_server.server']
IMPORT_CHECK = r"(?<![\w.])(?:baidu_mcp_server)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BAIDU_MCP_SERVER_HELP = [
    "# baidu_mcp_server - مكتبة baidu_mcp_server للغة APL",
]

_BAIDU_MCP_SERVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _baidu_mcp_server_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BAIDU_MCP_SERVER_CONSTS:
        return BAIDU_MCP_SERVER_CONSTS[word]
    if word in BAIDU_MCP_SERVER_FUNCS:
        return BAIDU_MCP_SERVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BAIDU_MCP_SERVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BAIDU_MCP_SERVER_TOKEN.sub(_baidu_mcp_server_replace, text)
