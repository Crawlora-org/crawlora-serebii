use crawlora_serebii::{Client, ModelSerebiiIndexResponseDoc, SerebiiAbilitydexAbilityListParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .serebii
        .abilitydex_ability_list(Default::default())
        .await?;
    let data: ModelSerebiiIndexResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
