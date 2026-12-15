use crawlora_comc::{Client, ComcSearchParams, ModelComcSearchResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .comc
        .search(ComcSearchParams {
            query: Some("Jordan".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelComcSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
