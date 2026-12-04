# 🟥1️⃣ Fisher information

Fisher information measures how sensitive an observation's log-likelihood is to small changes in a parameter. Under suitable conditions, more information permits more precise estimation.

## 🟩2️⃣ Definition and example

Let $p(x;\theta)$ be a density or probability mass function with scalar parameter $\theta$. The score is $S_\theta(x)=\partial_\theta\log p(x;\theta)$. For one observation, Fisher information is the expected squared score under $X\sim p(\cdot;\theta)$.

$$
\mathcal I(\theta)=\mathbb E_\theta\!\left[S_\theta(X)^2\right].
$$

For example, when $X\sim N(\mu,\sigma^2)$ and the variance is known, the score for the mean is $(X-\mu)/\sigma^2$. The information from one observation is therefore $1/\sigma^2$. A smaller variance yields more information about the same mean.

Under the regularity conditions and with $\mathcal I(\theta)>0$, the [[Cramér–Rao bound]] gives a minimum variance of $1/\mathcal I(\theta)$ for an unbiased estimator of $\theta$. The [[score function]] provides the starting point for computing the information in this bound.
