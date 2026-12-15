require_relative "lib/crawlora/comc/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-comc"
  spec.version = Crawlora::Comc::VERSION
  spec.summary = "COMC API client for Crawlora (3 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted COMC API. Access trading-card categories, listing details, and search. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=comc-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-comc", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-comc/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
