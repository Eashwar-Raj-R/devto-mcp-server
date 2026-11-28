import os
import logging

from fastmcp import FastMCP

from dev_to import create_article_dev_to, update_article_dev_to, list_my_article_dev_to, get_article_dev_to

mcp = FastMCP('dev.to')

@mcp.tool(name='health', description='This tool helps to check that the server is running')
def health():
    return {'message':'ok'}

@mcp.tool(name='list_my_articles', description='This tool allows the client to get all the article belong to the user in dev.to')
def list_my_articles():
    result = list_my_article_dev_to()
    
    return result

@mcp.tool(name='get_article', description='This tool allows the client to retrieve a single published article given its unique numerical ID')
def get_article(id : int):

    if id is None:
            logging.error(f'ID is Empty')
            return {'message' : 'ID cannot be empty to retrieve a article'}
    
    result = get_article_dev_to(id)
    
    return result

@mcp.tool(name='post_article', description='This tool allows the client to create a new article in dev.to')
def post_article(title: str, content: str, series: str | None = None,
                 cover_image: str | None = None, canonical_url: str | None = None,
                 description: str | None = None, tags: str | None = None,
                 published: bool = False):

    try:
        if title is None or content is None:
            logging.error(f'Title/Content is Empty')
            return {'message' : 'title/content cannot be empty'}

        result = create_article_dev_to(title, content, series, cover_image, canonical_url, description, tags, published)

        return result

    except Exception as e:
        logging.exception("Failed to publish article")
        return {"success": False, "message": str(e)}

@mcp.tool(name='update_article', description='This tool allows the client to update a existing article in dev.to')
def update_article(id :int, title: str, content: str, series: str | None = None,
                 cover_image: str | None = None, canonical_url: str | None = None,
                 description: str | None = None, tags: str | None = None,
                 published: bool = False):

    try:
        if id is None:
            logging.error(f'ID is Empty')
            return {'message' : 'ID cannot be empty to update a article'}
    
        if title is None or content is None:
            logging.error(f'Title/Content is Empty')
            return {'message' : 'title/content cannot be empty'}

        result = update_article_dev_to(id, title, content, series, cover_image, canonical_url, description, tags, published)

        return result

    except Exception as e:
        logging.exception("Failed to update article")
        return {"success": False, "message": str(e)}

if __name__ == '__main__':
    mcp.run()
