use crawlora_twitch::{Client, ModelTwitchSearchResponseDoc, TwitchSearchParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .twitch
        .search(TwitchSearchParams {
            query: Some("chess".to_owned()),
            limit: Some(3),
            ..Default::default()
        })
        .await?;
    let data: ModelTwitchSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
