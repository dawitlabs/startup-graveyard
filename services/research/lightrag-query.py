import asyncio,os,sys
from lightrag import LightRAG,QueryParam
from lightrag.llm.openai import openai_complete_if_cache,openai_embed
async def main():
    from lightrag.utils import EmbeddingFunc
    if not os.environ.get("OPENAI_API_KEY"): raise ValueError("Missing API key")
    async def llm(prompt,**kwargs): return await openai_complete_if_cache("gpt-4o-mini",prompt,**kwargs)
    rag=LightRAG(working_dir=os.environ["APPROVED_RAG_DIR"],llm_model_func=llm,embedding_func=EmbeddingFunc(embedding_dim=1536,max_token_size=8192,func=openai_embed))
    await rag.initialize_storages()
    try: print(await rag.aquery(sys.argv[1],param=QueryParam(mode="hybrid",only_need_context=True)))
    finally: await rag.finalize_storages()
asyncio.run(main())
