# Bangladesh vs South Asia on V-Dem's Electoral Democracy Index, 1990-latest
# Install once:  install.packages(c("tidyverse", "remotes")); remotes::install_github("vdeminstitute/vdemdata")
# Or download the Country-Year Core CSV from https://v-dem.net/data/ and use read_csv() instead.

library(tidyverse)
library(vdemdata)   # gives the object `vdem`

south_asia <- c("Afghanistan", "Bangladesh", "Bhutan", "India",
                "Maldives", "Nepal", "Pakistan", "Sri Lanka")

df <- vdem %>%
  filter(country_name %in% south_asia, year >= 1990) %>%
  select(country = country_name, year,
         edi  = v2x_polyarchy,            # Electoral Democracy Index (0-1)
         low  = v2x_polyarchy_codelow,    # lower bound of uncertainty
         high = v2x_polyarchy_codehigh)   # upper bound

write_csv(df, "south_asia_edi_1990_latest.csv")   # share this on GitHub

# 1. Rank in South Asia for each year
ranks <- df %>%
  group_by(year) %>%
  mutate(rank = min_rank(desc(edi)), n = sum(!is.na(edi))) %>%
  ungroup()
ranks %>% filter(country == "Bangladesh") %>% select(year, edi, rank, n) %>% print(n = Inf)

# 2. Summary by decade: mean, sd, and change
df %>%
  mutate(decade = paste0(floor(year / 10) * 10, "s")) %>%
  group_by(country, decade) %>%
  summarise(mean_edi = mean(edi, na.rm = TRUE), sd_edi = sd(edi, na.rm = TRUE), .groups = "drop") %>%
  pivot_wider(names_from = decade, values_from = c(mean_edi, sd_edi)) %>%
  print()

# 3. Change from 1990 to latest year
latest <- max(df$year)
df %>% filter(year %in% c(1990, latest)) %>%
  select(country, year, edi) %>%
  pivot_wider(names_from = year, values_from = edi, names_prefix = "y") %>%
  mutate(change = .data[[paste0("y", latest)]] - y1990) %>%
  arrange(desc(change)) %>% print()

# 4. Chart A: Bangladesh with uncertainty band, others in grey
ggplot(df, aes(year, edi, group = country)) +
  geom_line(data = filter(df, country != "Bangladesh"), colour = "grey75") +
  geom_ribbon(data = filter(df, country == "Bangladesh"),
              aes(ymin = low, ymax = high), fill = "#1b7837", alpha = 0.2) +
  geom_line(data = filter(df, country == "Bangladesh"), colour = "#1b7837", linewidth = 1.2) +
  geom_vline(xintercept = c(1991, 2007, 2014, 2024), linetype = "dashed", colour = "grey40") +
  labs(title = "Bangladesh's electoral democracy score vs South Asia, 1990-latest",
       subtitle = "Shaded band = V-Dem uncertainty interval. Grey lines = other South Asian countries.",
       x = NULL, y = "Electoral Democracy Index (0-1)",
       caption = "Source: V-Dem dataset (cite version). Analysis: politixplume.me") +
  theme_minimal()
ggsave("chart_bd_trend.png", width = 9, height = 5.5, dpi = 300)

# 5. Chart B: Bangladesh's rank over time
ranks %>% filter(country == "Bangladesh") %>%
  ggplot(aes(year, rank)) + geom_step(colour = "#1b7837", linewidth = 1) +
  scale_y_reverse(breaks = 1:8) +
  labs(title = "Bangladesh's rank among South Asian countries (1 = most democratic)",
       x = NULL, y = "Rank", caption = "Source: V-Dem") +
  theme_minimal()
ggsave("chart_bd_rank.png", width = 9, height = 4, dpi = 300)
