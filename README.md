# StageTEN — Work Showcase

This repository is a selection of work from **StageTEN**: two marketing reports and several Python automation scripts. It serves as part of my **marketing data analyst** portfolio. There is no single central topic—it is a showcase of deliverables and tools.

---

## Reports

### Empower By U vs. Shopify App Downloader

This report compares **Empower By U** performance with the **Shopify app downloader** channel: app download trends and Shopify-related KPIs to support channel and campaign decisions.

![App download](Pictures/Empower By U/app download.png)  
*App download.*

![Shopify KPI](Pictures/Empower By U/shopify kpi.png)  
*Shopify KPI.*

**Full report:** [EMPOWER BY U VS. SHOPIFY APP DOWNLOADER.pdf](EMPOWER%20BY%20U%20VS.%20SHOPIFY%20APP%20DOWNLOADER.pdf)

---

### TGT Wrap Report

This report wraps up TGT (T.com) activity: commerce summary, checkout click trends, creative vs. unique product clicks, product breakdown, and poll votes—giving a concise view of performance and engagement.

![T.com commerce summary](Pictures/TGT/T.com commerce summary.png)  
*T.com commerce summary.*

![Checkout Click Timeseries](Pictures/TGT/Checkout Click Timeseries.png)  
*Checkout click timeseries.*

![Creative vs. Unique Product Clicks](Pictures/TGT/Creative vs. Unique Product Clicks.png)  
*Creative vs. unique product clicks.*

**Full report:** [TGT Wrap Report.pdf](TGT%20Wrap%20Report.pdf)

---

## Automation Scripts

These scripts support reporting and operations at StageTEN: HubSpot deal naming and amount/length formatting, Shopify app downloader event processing, and email/duplicate handling.


| Script / folder                                                                                                                                                                          | Purpose                                                                                                     |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| [Hubspot_Deal_Name_Generator/NameGenerator.py](Hubspot_Deal_Name_Generator/NameGenerator.py)                                                                                             | Generate deal names from CSV (e.g. PROD_/SaaS_ prefix, customer, contract length).                          |
| [Hubspot_Amount_Length_Generator/Amount_Length.py](Hubspot_Amount_Length_Generator/Amount_Length.py)                                                                                     | Format deal amount and contract length for HubSpot (e.g. "X k*", "12 Note: …").                             |
| [Shopify_App_downloader_Stat/1_Shopify_App_Downloader_Fullsteps_sort.py](Shopify_App_downloader_Stat/1_Shopify_App_Downloader_Fullsteps_sort.py)                                         | Process app install/uninstall/closed events; output installed-but-uninstalled and installed-and-kept lists. |
| [Tom_ListTraceEmailAndDuplicate/FindDup/FindDup.py](Tom_ListTraceEmailAndDuplicate/FindDup/FindDup.py)                                                                                   | Mark duplicates by website (pandas groupby + cumcount).                                                     |
| [Tom_ListTraceEmailAndDuplicate/wesite_to_email_backtrace/use_website_find_all_the_email.py](Tom_ListTraceEmailAndDuplicate/wesite_to_email_backtrace/use_website_find_all_the_email.py) | Website-to-email backtrace / email discovery.                                                               |


### Code highlights

**HubSpot deal name construction** (prefix by type, customer, contract length). See [Hubspot_Deal_Name_Generator/NameGenerator.py](Hubspot_Deal_Name_Generator/NameGenerator.py).

```python
# Determine the prefix based on the 'Type' column
if row['Type'] == 'P':
    prefix = 'PROD_'
elif row['Type'] == 'L':
    prefix = 'SaaS_'
else:
    prefix = 'N/A type_'

# Construct the 'Name' value
name = f"{prefix}{row['Customer']}_{row['Contract length']}month_230515"
output_data.append({'Name': name})
```

**Duplicate marking by website** (pandas groupby + cumcount). See [Tom_ListTraceEmailAndDuplicate/FindDup/FindDup.py](Tom_ListTraceEmailAndDuplicate/FindDup/FindDup.py).

```python
input_data = pd.read_csv(input_path)
# Create 'Duplicate' column: 1st occurrence blank, 2nd+ numbered
input_data['Duplicate'] = input_data.groupby('Website').cumcount() + 1
input_data['Duplicate'] = input_data['Duplicate'].replace(1, '')
input_data.to_csv('output.csv', index=False)
```

**Shopify app lifecycle** (installed vs uninstalled vs kept, set logic). See [Shopify_App_downloader_Stat/1_Shopify_App_Downloader_Fullsteps_sort.py](Shopify_App_downloader_Stat/1_Shopify_App_Downloader_Fullsteps_sort.py).

```python
for row in data:
    event, email = row['Event'], row['Shop email']
    if event == 'Installed':
        installed_emails.add(email)
    elif event == 'Uninstalled':
        uninstalled_emails.add(email)
    elif event == 'Store closed':
        closed_emails.add(email)

installed_but_uninstalled = list(installed_emails.intersection(uninstalled_emails))
kept_emails = installed_emails - uninstalled_emails - closed_emails
```

**Deal amount and contract length formatting** for HubSpot. See [Hubspot_Amount_Length_Generator/Amount_Length.py](Hubspot_Amount_Length_Generator/Amount_Length.py).

```python
if row['Deal Amount'] == '':
    deal_amount = 'N/A k*'
else:
    deal_amount = str(int(row['Deal Amount']) / 1000) + ' k*'

if row['Contract Length'] == '':
    contract_length = 'N/A'
elif int(row['Contract Length']) > 12:
    contract_length = '12 Note: @Tina Updated next year'
else:
    contract_length = row['Contract Length']

output_data.append({'Deal': deal_amount + ' ' + contract_length})
```

---

## Tools and Technologies


| Tools and Technologies | Documentation                                                                                    |
| ---------------------- | ------------------------------------------------------------------------------------------------ |
| Language               | [Python](https://www.python.org/)                                                                |
| Libraries              | [pandas](https://pandas.pydata.org/), [csv](https://docs.python.org/3/library/csv.html) (stdlib) |
| Data                   | CSV (export/import for HubSpot, Shopify, email lists)                                            |
| Tools                  | [VS Code](https://code.visualstudio.com/) / Cursor                                               |


**Skill highlights:**

- **Python + CSV**: Read/write CSV with `csv.DictReader` and `DictWriter`; build deal names and formatted fields from type, customer, and contract columns.
- **pandas**: Group-by and `cumcount()` for duplicate detection by website; set operations for install/uninstall/closed lifecycle segmentation.
- **Automation for reporting**: Scripts reduce manual work for deal naming, amount/length prep, and app-downloader list cleanup.

---

