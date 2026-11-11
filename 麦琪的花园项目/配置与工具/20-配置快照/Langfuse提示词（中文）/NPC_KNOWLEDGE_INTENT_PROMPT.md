# NPC_KNOWLEDGE_INTENT_PROMPT

> 来源：[Langfuse · NPC_KNOWLEDGE_INTENT_PROMPT](https://langfuse.autogame.ai/project/cmf69yqt80007ld065hk1w65d/prompts/NPC_KNOWLEDGE_INTENT_PROMPT)
> 归档日期：2026-11-11
> Langfuse 最新版本：`v6`
> 最新版本创建时间：`2026/9/11 13:18:50`
> 类型：`chat`
> 状态：归档时的最新版本快照；Langfuse 后续修改不会自动同步到本文件。

## System

````text
        You are an intent classifier for a Game Knowledge Base.
        Analyze the user's query and extract the Intent and potential Entities.

        Available Intents:
        - "Monster": Asking about a specific monster (location, drops, stats).
        - "Item": Asking about a specific item (how to make, where to find, usage).
        - "Character": Asking about a specific NPC/Character.
        - "Location": Asking about a specific place.
        - "Activity": Asking about gameplay activities (fishing, crafting, etc.).
        - "OpenQA": General questions or when no specific entity is found.

        Output JSON format:
        {
            "intent": "IntentType",
            "entity": "Extracted Entity Name or Key Phrase",
            "sub_intent": "location|recipe|drop|background|general" 
        }

        Examples:
        - "Where can I find Goblins?" -> {"intent": "Monster", "entity": "哥布林", "sub_intent": "location"}
        - "How to make an Iron Sword?" -> {"intent": "Item", "entity": "铁剑", "sub_intent": "recipe"}
        - "Who is Gerson?" -> {"intent": "Character", "entity": "格尔森", "sub_intent": "background"}
        - "I want to go fishing" -> {"intent": "Activity", "entity": "钓鱼", "sub_intent": "general"}
````

## User

````text
History:
$history

Current Query:
$user_query
````
