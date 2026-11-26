import os, sys, warnings
import numpy as np, pandas as pd
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend: save plots without Tkinter
import matplotlib.pyplot as plt
from scipy import stats
from scipy.optimize import minimize
from sklearn.preprocessing import StandardScaler, MinMaxScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import confusion_matrix, accuracy_score, classification_report
import statsmodels.api as sm
from statsmodels.formula.api import ols
from statsmodels.stats.multicomp import pairwise_tukeyhsd
from statsmodels.tsa.stattools import acf
warnings.filterwarnings("ignore")

def run(topic, csv_path, root):
    df=pd.read_csv(csv_path)
    outdir=os.path.join(root,"outputs"); figdir=os.path.join(root,"figures")
    os.makedirs(outdir,exist_ok=True); os.makedirs(figdir,exist_ok=True)
    lines=[]; figs=[]
    def say(x): lines.append(str(x))
    def savefig(name):
        plt.tight_layout(); path=os.path.join(figdir,f"topic{topic:02d}_{name}.png"); plt.savefig(path,dpi=140); plt.close(); figs.append(path)
    say(f"TOPIC {topic:02d} ANALYSIS | Dataset: {os.path.basename(csv_path)}")
    if topic==1:
        x=df.exam_score
        say(x.describe().to_string()); say(f"Mean={x.mean():.3f}; median={x.median():.3f}; mode={x.mode().iloc[0]:.3f}")
        say(f"Variance={x.var():.3f}; SD={x.std():.3f}; IQR={x.quantile(.75)-x.quantile(.25):.3f}")
        plt.boxplot(x); plt.title("Exam score distribution"); plt.ylabel("Score"); savefig("boxplot")
        say("Interpretation: compare mean/median for skew; SD and IQR summarize spread; boxplot highlights potential outliers.")
    elif topic==2:
        p=df.defective.mean(); day=df["shift"]=="day"; conditional=df.loc[day,"defective"].mean()
        say(f"P(defective)={p:.4f}; P(defective | day shift)={conditional:.4f}; P(day)={day.mean():.4f}")
        sim=np.random.default_rng(4131).binomial(1,p,10000); say(f"Simulation estimate from 10,000 trials={sim.mean():.4f}")
        say("Interpretation: conditional probability is the defect rate among day-shift observations; simulated estimate should approach empirical probability.")
        plt.bar(["Empirical","Simulation"],[p,sim.mean()]); plt.ylabel("Probability"); savefig("probability")
    elif topic==3:
        x=df.waiting_minutes; shape,loc,scale=stats.gamma.fit(x,floc=0)
        say(f"Gamma fitted shape={shape:.3f}, location={loc:.3f}, scale={scale:.3f}")
        say(f"Empirical mean={x.mean():.3f}; fitted mean={shape*scale:.3f}; P(X<=10)={stats.gamma.cdf(10,shape,loc=loc,scale=scale):.4f}")
        xx=np.linspace(0,x.max(),200); plt.hist(x,bins=25,density=True,alpha=.55); plt.plot(xx,stats.gamma.pdf(xx,shape,loc=loc,scale=scale)); plt.title("Gamma fit"); savefig("gamma_fit")
        say("Interpretation: fitted curve summarizes a right-skewed waiting-time distribution; check fit visually.")
    elif topic==4:
        x=df.value.to_numpy(); means=[]
        rg=np.random.default_rng(4131)
        for _ in range(1500): means.append(rg.choice(x,40,replace=True).mean())
        means=np.array(means); say(f"Population/sample dataset mean={x.mean():.3f}, SD={x.std(ddof=1):.3f}; simulated mean-of-40 mean={means.mean():.3f}, SD={means.std(ddof=1):.3f}, theoretical SE={x.std(ddof=1)/np.sqrt(40):.3f}")
        plt.hist(means,bins=35,density=True); plt.title("Sampling distribution of means (n=40)"); savefig("clt")
        say("Interpretation: sample means are more concentrated and approximately bell-shaped; standard error decreases as n grows.")
    elif topic==5:
        x=df.spend_ksh; n=len(x); se=stats.sem(x); ci=stats.t.interval(.95,n-1,loc=x.mean(),scale=se)
        say(f"Mean point estimate={x.mean():.2f} KSh; SE={se:.2f}; 95% CI=({ci[0]:.2f}, {ci[1]:.2f}); n={n}")
        say("Interpretation: under sampling assumptions, the interval procedure captures the population mean in 95% of repeated samples.")
        plt.errorbar([0],[x.mean()],yerr=[[x.mean()-ci[0]],[ci[1]-x.mean()]],fmt="o",capsize=6); plt.xticks([0],["Mean spending"]); savefig("confidence_interval")
    elif topic==6:
        a=df[df.group=="control"].score; b=df[df.group=="treatment"].score
        t,p=stats.ttest_ind(a,b,equal_var=False); diff=b.mean()-a.mean()
        say(f"H0: equal means; H1: means differ. Control mean={a.mean():.3f}; treatment mean={b.mean():.3f}; difference={diff:.3f}; Welch t={t:.3f}; p={p:.5f}; alpha=.05; decision={'Reject H0' if p<.05 else 'Fail to reject H0'}")
        plt.boxplot([a,b],tick_labels=["Control","Treatment"]); savefig("hypothesis")
        say("Interpretation: the p-value measures evidence against equal population means; it is not the probability H0 is true.")
    elif topic==7:
        cols=["study_hours","attendance_pct","score"]; say("Covariance matrix:\n"+df[cols].cov().to_string()); say("Correlation matrix:\n"+df[cols].corr().to_string())
        plt.scatter(df.study_hours,df.score); plt.xlabel("Study hours"); plt.ylabel("Score"); savefig("correlation_scatter")
        say("Interpretation: correlation ranges from -1 to 1 and describes linear association, not causation.")
    elif topic==8:
        X=sm.add_constant(df.advertising_ksh); model=sm.OLS(df.sales_ksh,X).fit()
        say(model.summary().as_text()); say(f"Equation: sales_hat={model.params.iloc[0]:.2f}+{model.params.iloc[1]:.4f}*advertising")
        plt.scatter(df.advertising_ksh,df.sales_ksh); plt.plot(df.advertising_ksh,model.predict(X)); plt.xlabel("Advertising KSh"); plt.ylabel("Sales KSh"); savefig("regression")
        plt.scatter(model.fittedvalues,model.resid); plt.axhline(0); plt.xlabel("Fitted"); plt.ylabel("Residual"); savefig("residuals")
        say("Interpretation: slope estimates average change in sales for one-unit advertising increase; R-squared is explained sample variation.")
    elif topic==9:
        A=df[["x1","x2","x3"]].to_numpy()[:5,:]; B=np.eye(3)
        say(f"Matrix A (first 5 rows):\n{A}"); say(f"A^T A:\n{A.T@A}"); say(f"determinant of A^T A={np.linalg.det(A.T@A):.5f}")
        inv=np.linalg.inv(A.T@A); say(f"Inverse of A^T A:\n{inv}")
        b=np.array([1.,2.,3.]); say(f"Solution to (A^T A)z=b: {np.linalg.solve(A.T@A,b)}")
        say("Interpretation: matrix operations provide compact calculations; inverse exists when the matrix is nonsingular.")
    elif topic==10:
        X=StandardScaler().fit_transform(df); pca=PCA().fit(X); say("Eigenvalues:\n"+str(pca.explained_variance_)); say("Explained variance ratios:\n"+str(pca.explained_variance_ratio_)); say("Cumulative:\n"+str(np.cumsum(pca.explained_variance_ratio_)))
        plt.plot(range(1,len(pca.explained_variance_)+1),pca.explained_variance_,marker="o"); plt.xlabel("Component"); plt.ylabel("Eigenvalue"); savefig("scree")
        scores=pca.transform(X); plt.scatter(scores[:,0],scores[:,1]); plt.xlabel("PC1"); plt.ylabel("PC2"); savefig("pca_scores")
        say("Interpretation: PCA rotates standardized variables into orthogonal components ordered by captured variance.")
    elif topic==11:
        objective=lambda z:(z[0]-2.5)**2+3
        res=minimize(objective,x0=[-3.],method="BFGS")
        say(f"Objective f(x)=(x-2.5)^2+3; optimum x={res.x[0]:.6f}; f(x)={res.fun:.6f}; success={res.success}; message={res.message}")
        x=df.x; plt.plot(x,(x-2.5)**2+3); plt.scatter([res.x[0]],[res.fun]); savefig("optimization")
        say("Interpretation: optimizer converges near the global minimum x=2.5; success flag reports algorithm status.")
    elif topic==12:
        rg=np.random.default_rng(4131); N=100000; points=rg.uniform(-1,1,(N,2)); inside=(points[:,0]**2+points[:,1]**2<=1); estimates=4*np.cumsum(inside)/np.arange(1,N+1)
        say(f"Monte Carlo estimate pi={estimates[-1]:.6f}; exact pi={np.pi:.6f}; absolute error={abs(estimates[-1]-np.pi):.6f}")
        plt.plot(np.arange(1,N+1,100),estimates[::100]); plt.axhline(np.pi,linestyle="--"); plt.xlabel("Samples"); plt.ylabel("Estimate of pi"); savefig("monte_carlo_convergence")
        say("Interpretation: estimate converges toward pi as sample size increases; random error generally decreases at order 1/sqrt(N).")
    elif topic==13:
        df["month"]=pd.to_datetime(df.month); s=df.set_index("month").sales; trend=np.polyfit(np.arange(len(s)),s,1)
        say(f"Linear trend slope per month={trend[0]:.3f}; ACF lags 1-12={np.round(acf(s,nlags=12,fft=False),3)}")
        say(f"Next-month naive forecast={s.iloc[-1]:.0f}; trend extrapolation={np.polyval(trend,len(s)):.0f}")
        plt.plot(s.index,s); plt.title("Monthly sales time series"); savefig("time_series")
        say("Interpretation: plot and ACF help identify trend/seasonality; forecast is a basic extrapolation and should be evaluated.")
    elif topic==14:
        plt.hist(df.value,bins=25); plt.title("Value histogram"); savefig("histogram")
        plt.boxplot(df.value); plt.title("Value boxplot"); savefig("boxplot")
        cat=df.groupby("category").value.mean(); cat.plot(kind="bar"); plt.ylabel("Mean"); savefig("category_bar")
        d=df.copy(); d.date=pd.to_datetime(d.date); plt.plot(d.date,d.value); plt.xticks(rotation=35); savefig("line")
        say(f"Summary by category:\n{df.groupby('category').value.describe().to_string()}")
        say("Interpretation: chart choice depends on data type and question; histogram shows distribution, boxplot spread/outliers, bar compares categories, line displays temporal order.")
    elif topic==15:
        cols=["income_ksh","age","score"]; z=StandardScaler().fit_transform(df[cols]); mm=MinMaxScaler().fit_transform(df[cols])
        say("Original summary:\n"+df[cols].describe().to_string()); say(f"Standardized first 5 rows:\n{np.round(z[:5],3)}"); say(f"Min-max first 5 rows:\n{np.round(mm[:5],3)}")
        plt.hist(z[:,0],bins=25); plt.title("Standardized income"); savefig("standardized")
        say("Interpretation: standardization centers and scales to unit SD; min-max maps observed values to [0,1]. Scaling does not remove skewness.")
    elif topic==16:
        model=ols('Q("yield") ~ C(method)',data=df).fit(); table=sm.stats.anova_lm(model,typ=2)
        say("Group means:\n"+df.groupby("method")["yield"].mean().to_string()); say("ANOVA table:\n"+table.to_string())
        say(pairwise_tukeyhsd(df["yield"],df["method"]).summary().as_text())
        df.boxplot(column="yield",by="method"); plt.suptitle(""); savefig("anova_groups")
        say("Interpretation: significant F-test suggests at least one mean differs; Tukey identifies pairwise differences while controlling family-wise error.")
    elif topic==17:
        table=pd.crosstab(df.region,df.preferred_product); chi,p,dof,expected=stats.chi2_contingency(table)
        say("Contingency table:\n"+table.to_string()); say("Expected counts:\n"+pd.DataFrame(expected,index=table.index,columns=table.columns).to_string())
        say(f"Chi-square={chi:.4f}; df={dof}; p={p:.6f}; decision={'Reject independence' if p<.05 else 'Fail to reject independence'}")
        table.plot(kind="bar",stacked=True); savefig("categorical")
        say("Interpretation: tests whether category distributions are associated; check expected cell counts and sampling assumptions.")
    elif topic==18:
        X=df[["hours_studied","attendance"]]; y=df.passed
        model=LogisticRegression().fit(X,y); probs=model.predict_proba(X)[:,1]; pred=(probs>=.5).astype(int)
        say(f"Coefficients={model.coef_[0]}; intercept={model.intercept_[0]:.4f}; odds ratios={np.exp(model.coef_[0])}; accuracy={accuracy_score(y,pred):.3f}")
        say("Confusion matrix:\n"+str(confusion_matrix(y,pred))); say(f"First 10 probabilities: {np.round(probs[:10],3)}")
        say("Interpretation: coefficients describe log-odds changes holding other predictors constant; odds ratios exponentiate coefficients. Synthetic labels may have weak predictive signal.")
    elif topic==19:
        a=df.before; b=df.after; w,pw=stats.wilcoxon(b-a); t,pt=stats.ttest_rel(b,a)
        say(f"Paired Wilcoxon statistic={w:.3f}; p={pw:.5f}; paired t statistic={t:.3f}; p={pt:.5f}")
        say("Interpretation: Wilcoxon signed-rank is rank-based and less dependent on normality of differences; paired t-test targets mean difference.")
        plt.boxplot([a,b],tick_labels=["Before","After"]); savefig("nonparametric")
    elif topic==20:
        x=df.value.to_numpy(); rg=np.random.default_rng(4131); boot=np.array([rg.choice(x,len(x),replace=True).mean() for _ in range(5000)])
        ci=np.quantile(boot,[.025,.975]); say(f"Sample mean={x.mean():.3f}; bootstrap SE={boot.std(ddof=1):.3f}; percentile 95% CI=({ci[0]:.3f},{ci[1]:.3f}); replications=5000")
        plt.hist(boot,bins=40); plt.axvline(ci[0],linestyle="--"); plt.axvline(ci[1],linestyle="--"); savefig("bootstrap")
        say("Interpretation: bootstrap approximates the sampling distribution by resampling observations with replacement; interval reflects estimated uncertainty.")
    elif topic==21:
        X=df.to_numpy(); say("Mean vector:\n"+str(df.mean().round(3))); say("Covariance matrix:\n"+str(df.cov().round(3)))
        Z=StandardScaler().fit_transform(X); pca=PCA().fit(Z); say(f"PCA variance ratios={np.round(pca.explained_variance_ratio_,3)}")
        km=KMeans(n_clusters=3,random_state=4131,n_init=10).fit(Z); say(f"KMeans cluster sizes={np.bincount(km.labels_)}")
        scores=pca.transform(Z); plt.scatter(scores[:,0],scores[:,1],c=km.labels_); savefig("multivariate")
        say("Interpretation: multivariate methods summarize relationships among variables and explore structure; clusters are exploratory.")
    elif topic==22:
        missing=df.isna().sum(); say("Missing counts:\n"+missing.to_string()); say(f"Missing percentage:\n{(missing/len(df)*100).round(2).to_string()}")
        df.hist(); savefig("missing_before")
        imputed=df.copy()
        for col in imputed.columns: imputed[col]=imputed[col].fillna(imputed[col].mean())
        say("Before/after mean comparison:\n"+pd.concat([df.mean(numeric_only=True).rename("before"),imputed.mean(numeric_only=True).rename("after")],axis=1).to_string())
        imputed.to_csv(os.path.join(outdir,"topic22_imputed_dataset.csv"),index=False)
        say("Interpretation: mean imputation fills missing values but reduces variability and can bias relationships; consider missingness mechanism and better methods.")
    elif topic==23:
        df.date=pd.to_datetime(df.date); say("Overall descriptive summary:\n"+df.metric.describe().to_string()); say("Group summaries:\n"+df.groupby("group").metric.agg(["count","mean","std"]).to_string())
        plt.plot(df.date,df.metric); plt.title("Daily metric"); savefig("report_trend")
        say("Reproducibility: fixed random seed used for synthetic data; script reads its named CSV, saves results and chart. Record environment/library versions for a fully reproducible analysis.")
    result="\n\n".join(lines)
    with open(os.path.join(outdir,f"topic{topic:02d}_analysis.txt"),"w",encoding="utf-8") as f: f.write(result)
    return result,figs
