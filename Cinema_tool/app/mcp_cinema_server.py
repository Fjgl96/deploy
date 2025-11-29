from fastmcp import FastMCP
import httpx, os

mcp = FastMCP("cinema-tool", stateless_http=True)

CINEMA_API = os.getenv("CINEMA_API_BASE", "https://cinemarestservice-610199020496.us-west4.run.app/movies")

@mcp.tool(description="Obtiene la cartelera de películas con ID, título y horarios.")
async def get_movie_list() -> str:
    async with httpx.AsyncClient() as client:
        response = await client.get(CINEMA_API)
        response.raise_for_status()
        data = response.json()
        return "\n".join(
            f"{m['id']}: {m['title']} — {', '.join(m['showtimes'])}" for m in data
        )

if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8080)