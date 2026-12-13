# Website Project - College-Town Home Sales

## What this site is for

This site is for anyone who wants to buy a house in these 18 college town areas: 
1. Ann Arbor, Michigan: University of Michigan
2. Athens, Georgia: University of Georgia
3. Carrboro, North Carolina — University of North Carolina at Chapel Hill
4. Champaign, Illinois: University of Illinois Urbana-Champaign
5. Chapel Hill, North Carolina: University of North Carolina at Chapel Hill
6. Charlottesville, Virginia: University of Virginia
7. Davis, California: University of California, Davis
8. Gainesville, Florida: University of Florida
9. Iowa City, Iowa: University of Iowa
10. Lafayette, Indiana: Purdue University
11. Madison, Wisconsin: University of Wisconsin-Madison
12. Middleton, Wisconsin: University of Wisconsin-Madison
13. Newberry, Florida: University of Florida
14. Pittsboro, North Carolina: University of North Carolina at Chapel Hill
15. Savoy, Illinois: University of Illinois Urbana-Champaign
16. State College, Pennsylvania: Pennsylvania State University
17. Urbana, Illinois: University of Illinois Urbana-Champaign
18. West Lafayette, Indiana: Purdue University

If you are looking for regions with affordable housing prices or the best combination of affordability and proximity to a university, then this is the place for you! Feel free to explore the things you need!

## Live site

[https://your-username.github.io/your-repo-name/](https://davidgetongzhang.github.io/UIUC_housing/)

The dark-mode button follows your device setting until you choose a mode, then remembers your choice in that browser.
Select a column heading in any results or Insights table to sort it; select it again to reverse the order.
Sort icons indicate the active column and direction; controls provide hover and keyboard-focus feedback in both themes.
On phones and tablets, tables stack into labeled cards and the charts resize to fit the screen.
Charts and the map use a consistent blue, muted blue-gray, and orange palette; orange highlights answer cities and key results.
Charts label their axes and use theme-matched tooltips on monthly points and distance bins; hover, focus, or tap to see values.
The city comparison shows median prices and sale counts side by side for sales priced from $10,000 to $5,000,000, inclusive. Its selections are included in the shareable page address and are independent of the question filters.
Question 10 includes minimum and maximum distance-to-campus sliders synchronized with exact number inputs. Both endpoints are included, and the range is saved in the shareable page address.

## Data notes

The site's **Data and Methods** section describes the price scope, date calculations, missing-value handling, groupings, chart types, and dataset citation. See the [data description sheet](docs/data_description_sheet.md) for additional data-quality warnings.

The Question 9 map places cities at the median latitude and longitude of their sales. Its state boundaries come from the public-domain [Natural Earth 1:110m admin-1 data](https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_110m_admin_1_states_provinces.geojson). To regenerate the committed light and dark map backgrounds, download that GeoJSON and run `python3 scripts/make_us_map.py path/to/ne_110m_admin_1_states_provinces.geojson`.

## Tools I used

GitHub Copilot Pro (for more information: https://github.com/features/copilot)

## Citation

College-town home sales dataset, version 1.0 (2026). University of Illinois-Deloitte Foundation Center for Business Emerging Technologies. Data collected March 2026.
