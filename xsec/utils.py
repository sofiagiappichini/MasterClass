# Plotting function
from matplotlib import pyplot as plt

colors = [
    "#003366",  # Dark blue
    "#A1D99B",  # Light green
    "#66C2A5",  # Lighter green 
    "#CBAACB"   # Lilac 
]

# Luminosity in pb-1, since cross-section is in pb
lumi =10.8e6 

# Stacking backgrounds, log scale, signal is a line histogram
def plot(data, variables, nr, nc, nbin, do_log = False):

    if len(variables) != nr*nc:
        print(f"Error: expected number of variables is {nr*nc}, please adjust.")
        return
        
    fig, axs = plt.subplots(nrows=nr, ncols=nc, figsize=(nc*8, nr*8))

    # Split the input dataframe into signal and background, according to 'Process'
    df_sig = data[(data["Process"] == "wzp6_ee_eeH_Htautau_ecm240") | 
                  (data["Process"] == "wzp6_ee_mumuH_Htautau_ecm240")]
    
    df_ZZ = data[data["Process"]  == "p8_ee_ZZ_ecm240"]
    df_WW = data[data["Process"]  == "p8_ee_WW_ecm240"]
    df_LL = data[(data["Process"] == "p8_ee_Zqq_ecm240") | 
                 (data["Process"] == "wzp6_ee_mumu_ecm240") | 
                 (data["Process"] == "wzp6_ee_tautau_ecm240") | 
                 (data["Process"] == "wzp6_ee_ee_Mee_30_150_ecm240")]

    # Background datasets and labels
    backgrounds = {
        "ZZ": df_ZZ,
        "WW": df_WW,
        "LL": df_LL,
    }
    
    # Remove empty DataFrames from the backgrounds dictionary
    backgrounds = {name: df for name, df in backgrounds.items() if not df.empty}

    if len(variables)>1:
        axs = axs.flatten()
    for i, var in enumerate(variables):
        # Compute total yields and sort them in increasing order
        sorted_bkgs = sorted(backgrounds.items(), key=lambda item: len(item[1]))
        
        # Unpack sorted datasets and labels
        sorted_dfs    = [df[var] for name, df in sorted_bkgs]
        sorted_weight = [df['weight'] for name, df in sorted_bkgs]
        sorted_labels = [name for name, df in sorted_bkgs]
        sorted_colors = [colors[i+1] for i in [list(backgrounds.keys()).index(name) for name in sorted_labels]]
        
        # Plot signal
        axs[i].hist(df_sig[var], bins=nbin, color=colors[0], histtype='step', linewidth=2, label=f"Signal {var}", weights=df_sig["weight"])
        
        # Plot stacked backgrounds, sorted by total yield
        if sorted_dfs:
            axs[i].hist(sorted_dfs, bins=nbin, color=sorted_colors, stacked=True, label=sorted_labels, weights=sorted_weight)

        # Add legend and title
        axs[i].legend()
        axs[i].set_title(f"{var} Histogram")
        if do_log == True:
            axs[i].set_yscale('log')
        axs[i].set_xlabel(f"{var}")
        axs[i].set_ylabel("Events")
    plt.tight_layout()
    plt.show()