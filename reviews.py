"""Google reviews shown in the homepage testimonial section.

Each review: ("Reviewer name", stars_or_None, "Review text exactly as on Google", "")
- Texts are copied as they appear on Google, including the reviewers' own spelling.
- Reviews that Google showed cut off with "... More" end with an ellipsis; the card then links to Google for the full text.
- stars: the copied list did not include star ratings, so none are shown. Put 5 (or 4) if you want stars displayed.
- The 4th item (date) is left empty on purpose: 'x months ago' goes out of date quickly.
Add or remove reviews freely. Nothing here is invented.
"""
REVIEWS=[
("Rawat ji96",None,"Such a great digital marketing company in Dehradun. We hired them for our website development and SEO services, and the entire process was smooth and professional. They developed a user-friendly, fast, and SEO-friendly website that …",""),
("Himanshu Aggarwal",None,"I am generating 100s of leads for my business global traders by synexis technologies as it is handling my marketing campaign in dehradun. It has developed my website my google business profile and my instagram facebook promotional page with multiple promotional videos",""),
("Sumit Singh",None,"A big thank you to Rajat and Sidharth for building the RentKaro website exactly the way I envisioned it. It feels like they treated RentKaro as their own project, and that level of ownership is rare to find. Highly recommended for anyone looking for a trustworthy and skilled team.",""),
("ayush singh",None,"We’ve had a great experience working with Synexis Technologies for our clinic’s marketing. Their team is professional, responsive, and genuinely understands how to build a strong online presence for a healthcare practice. They took the time …",""),
("Nitin Verma",None,"Synexis technologies se humne apni website bnwayi and they did a well done job. After this we arw getting our App development done by them. They also managing our social media. I recommend if you are looking for best digital marketing …",""),
("Shivangi Gusain",None,"We had an amazing experience working with Synexis Technologies. Their team designed a modern, fast, and SEO-friendly website for our business and also helped us with digital marketing. They are highly professional, responsive, and always …",""),
("Kmr Sr",None,"Choosing Synexis Technologies was one of the best decisions for our business. They developed a professional website, optimized it for Google search, and created an effective digital marketing strategy that generated quality leads. Their …",""),
("Shivam Tyagi",None,"Synexis Technologies exceeded our expectations from day one. Their expertise in website design, search engine optimization (SEO), social media management, and online marketing has significantly improved our online presence. The team is …",""),
("SSF",None,"SSF Professionals is highly satisfied with the website development services provided by Synexis Technologies. Their team demonstrated professionalism, technical expertise, and responsiveness throughout the project. The website was delivered …",""),
("Luv Bhargava",None,"Very Good service and All Company members nature towards customer is excellent. They are the best digital marketing company in dehradun. I would always recommend their services to my friends and colleagues",""),
("Preeti yadav",None,"I've worked with multiple agencies before, but Synexis Technologies is truly next-level. Their SEO strategies actually deliver results my traffic has doubled, and I'm ranking on the first page for keywords I never thought possible. Synexis …",""),
("AMIT SINGH",None,"We were looking for a reliable digital marketing company in Dehradun, and Synexis Technologies exceeded our expectations. Their team helped us grow our online presence with effective strategies, and the results have been fantastic. Highly recommend their digital marketing services in Dehradun!",""),
("AJEET SINGH",None,"Outstanding experience with Synexis! We used their social media marketing services in Dehradun, and within a few weeks, we saw a noticeable boost in engagement and leads. They truly are a leading social media marketing company in Dehradun.",""),
("Vyomika Rawat",None,"I was searching for the top digital marketing services in Dehradun, and Synexis came highly recommended. Their team managed our campaigns with great attention to detail, and we’re already seeing measurable ROI. Very professional and responsive team!",""),
("Nishank Soni",None,"Their attention to detail is amazing. From content to visuals to running Facebook ads, the team took time to understand my goals and worked accordingly. Real-time reporting was a bonus. They're one of the most reliable digital marketing companies in Dehradun.",""),
("Kripa Kesarwani",None,"The team knows exactly what they're doing. From website redesign to running ads, they handled everything for my startup. If you're looking for a website design company in Dehradun, I'd say go for Synexis Technologies with no second thought.",""),
("Janhavi Bhalla",None,"Started SEO with them in March. It's July now, and we're ranking on top for most local keywords. Plus, my sales from the website have gone up. Best SEO company in Dehradun if you want long-term growth.",""),
("Kanu Arora",None,"They're a complete package of SEO, ads, content, design you name it. Within months, my local store started getting leads online. Easily the most efficient digital marketing company in Dehradun I've dealt with.",""),
("SHEHJAAN KHAN",None,"Very satisfied! I hired them for social media campaigns and honestly, the creatives they design are top-notch. My brand feels more alive online now. Creative and affordable digital marketing services in Dehradun.",""),
("ankit singh",None,"Maine apne business ke liye website development, SEO aur social media marketing services li. Team bahut professional hai aur har step clearly explain karti hai. Instagram aur Facebook se kaafi genuine leads mil rahi hain.",""),
("Kanika Satti",None,"The results speak for themselves. I started getting organic traffic in the first 6 weeks, thanks to their on-page and off-page SEO work. These guys offer real SEO services in Dehradun that work",""),
("Aanya Gaur",None,"Just got my website done with them. Clean design, mobile-friendly, and super fast. Exactly what I wanted! Highly recommend if you're searching for a web development company in Dehradun.",""),
("EASY ARABIC LEARNING",None,"Synexis Technologies worked for my website project, they are nice people in dealing as well as in designing projects. I hope best for them in coming years",""),
]
RATING=None
COUNT=None
