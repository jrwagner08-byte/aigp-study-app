import streamlit as st
import random
import json
from datetime import datetime, timedelta

st.set_page_config(page_title="AIGP Exam Prep", page_icon="\U0001f393", layout="wide")

# ========== AIGP BoK v2.1 Domain Content (Feb 2026) ==========

DOMAINS = {
  "I": {
    "title": "Understanding the Foundations of AI Governance",
    "questions": "16-20",
    "competencies": {
      "I.A": "Understand what AI is and why it needs governance",
      "I.B": "Establish and communicate organizational expectations for AI governance",
      "I.C": "Establish policies and procedures to apply throughout the AI life cycle"
    },
    "flashcards": [
      {"q": "What is Artificial Intelligence (AI)?", "a": "Systems designed to perform tasks that normally require human intelligence, such as recognizing patterns, making predictions, or generating content."},
      {"q": "What is Machine Learning (ML)?", "a": "A subset of AI where systems learn patterns from data instead of being explicitly programmed with rules."},
      {"q": "What is supervised learning?", "a": "ML using labeled training data (input-output pairs) so the model learns to predict correct outputs for new inputs."},
      {"q": "What is unsupervised learning?", "a": "ML that finds hidden patterns or groupings in data without labeled examples."},
      {"q": "What is reinforcement learning?", "a": "ML where an agent learns by interacting with an environment, receiving rewards or penalties for actions taken."},
      {"q": "What is generative AI?", "a": "AI systems that create new content (text, images, code, audio) based on patterns learned from training data. Examples include large language models."},
      {"q": "What is AI governance?", "a": "The policies, processes, roles, and controls that ensure AI systems are designed, developed, deployed, and used responsibly, safely, and in compliance with laws and organizational values."},
      {"q": "Why does AI need governance specifically?", "a": "AI has unique characteristics requiring governance: complexity, opacity, autonomy, speed/scale, potential for harm or misuse, data dependency, and probabilistic (non-deterministic) outputs."},
      {"q": "What are the common principles of responsible AI?", "a": "Fairness, safety and reliability, privacy and security, transparency and explainability, accountability, and human-centricity."},
      {"q": "What risks can AI pose to individuals?", "a": "Discrimination/bias, privacy violations, safety risks, manipulation, economic harm, and loss of autonomy in decision-making."},
      {"q": "What risks can AI pose to organizations?", "a": "Legal/regulatory non-compliance, reputational damage, financial loss, security vulnerabilities, and misalignment with organizational objectives."},
      {"q": "What risks can AI pose to society?", "a": "Widening inequality, erosion of trust, misinformation at scale, job displacement, environmental impact from compute, and threats to democratic processes."},
      {"q": "What are key AI governance stakeholder roles?", "a": "Governance board/committee, CPO/chief ethics officer, data scientists, legal/compliance, risk management, product/business owners, and end users."},
      {"q": "What does cross-functional collaboration mean in AI governance?", "a": "Bringing together diverse expertise (technical, legal, ethical, domain) to govern AI, since no single team has all necessary perspectives."},
      {"q": "How do governance approaches differ by organization?", "a": "They vary based on company size, maturity, industry, products/services, objectives, and risk tolerance."},
      {"q": "What is the difference between AI developers, providers, deployers, and users?", "a": "Developers build AI models; providers offer AI products/services; deployers integrate AI into their operations; users interact with the AI system. Each has different governance responsibilities."},
      {"q": "What policies should apply across the AI life cycle?", "a": "Use case assessment, risk management, ethics by design, data governance, model development standards, testing/validation, deployment/monitoring, documentation/reporting, and incident management."},
      {"q": "What is a use case assessment?", "a": "An evaluation at the start of an AI project to determine if AI is appropriate, what risks exist, and what governance controls are needed."},
      {"q": "What existing policies should be updated for AI?", "a": "Data privacy policies, security policies, data governance and intellectual property policies should all be evaluated and updated to address AI-specific considerations."},
      {"q": "What is third-party risk management for AI?", "a": "Policies, assessments, and contracts to manage risks from external AI vendors, data providers, and supply chain partners (e.g., procurement, human resources)."}
    ],
    "quiz": [
      {"q": "AI governance is primarily concerned with:", "options": ["A. Making AI systems run faster", "B. Ensuring AI is developed and used responsibly, safely, and in compliance with laws", "C. Reducing data storage costs", "D. Increasing model accuracy only"], "ans": "B", "exp": "AI governance focuses on responsible, safe, and compliant AI use across the full life cycle."},
      {"q": "Which is NOT a unique characteristic of AI requiring governance?", "options": ["A. Complexity and opacity", "B. Speed and scale", "C. Deterministic outputs", "D. Data dependency"], "ans": "C", "exp": "AI outputs are probabilistic (non-deterministic), which is one reason governance is needed. Deterministic outputs would be simpler to govern."},
      {"q": "Supervised learning uses:", "options": ["A. Unlabeled data only", "B. Labeled data with correct answers", "C. No training data", "D. Only reinforcement signals"], "ans": "B", "exp": "Supervised learning requires labeled examples so the model learns input-to-output mappings."},
      {"q": "A use case assessment should be performed:", "options": ["A. Only after deployment", "B. At the start of an AI project to determine appropriateness and risks", "C. Only for high-risk systems", "D. Only by the legal team"], "ans": "B", "exp": "Use case assessments happen early to evaluate whether AI is appropriate and what controls are needed."},
      {"q": "Which principle is NOT typically listed as a responsible AI principle?", "options": ["A. Fairness", "B. Transparency", "C. Profit maximization", "D. Accountability"], "ans": "C", "exp": "Core responsible AI principles include fairness, transparency, accountability, safety, privacy, and human-centricity. Profit maximization is a business objective, not an AI ethics principle."}
    ]
  },
  "II": {
    "title": "Understanding How Laws, Standards and Frameworks Apply to AI",
    "questions": "19-23",
    "competencies": {
      "II.A": "Understand how existing data privacy laws apply to AI",
      "II.B": "Understand how other types of existing laws apply to AI",
      "II.C": "Understand the main elements of AI-specific laws",
      "II.D": "Understand the main industry standards and tools that apply to AI"
    },
    "flashcards": [
      {"q": "How does GDPR apply to AI?", "a": "GDPR applies through transparency requirements, lawful basis for processing, data minimization, privacy by design, DPIAs, restrictions on automated decision-making (Article 22), and data subject rights."},
      {"q": "What is Article 22 of the GDPR?", "a": "It gives individuals the right not to be subject to decisions based solely on automated processing that produce legal or similarly significant effects, with exceptions for contracts, law, or explicit consent."},
      {"q": "What is a Data Protection Impact Assessment (DPIA)?", "a": "A process required under GDPR when processing is likely to result in high risk to individuals. AI systems often trigger DPIA requirements."},
      {"q": "How do nondiscrimination laws apply to AI?", "a": "Laws prohibit AI-driven discrimination in employment, credit, lending, housing, and insurance based on protected characteristics like race, gender, age, or disability."},
      {"q": "How do consumer protection laws apply to AI?", "a": "Laws prohibit unfair or deceptive acts/practices. AI systems making misleading claims or causing unfair outcomes can violate these laws."},
      {"q": "How do product liability laws apply to AI?", "a": "These laws address design and manufacturing defects. AI systems causing harm may trigger liability for defective design or inadequate warnings."},
      {"q": "What is the EU AI Act?", "a": "The world's first comprehensive AI-specific law. It classifies AI systems by risk level (prohibited, high-risk, limited-risk, minimal-risk) and imposes requirements accordingly."},
      {"q": "What are the EU AI Act risk categories?", "a": "Prohibited (unacceptable risk like social scoring), High-risk (e.g., employment, credit, law enforcement AI), Limited-risk (transparency obligations like chatbot disclosure), and Minimal-risk (no specific requirements)."},
      {"q": "What does the EU AI Act require for high-risk AI?", "a": "Risk management systems, data governance, technical documentation, record-keeping, transparency to users, human oversight, accuracy/robustness/cybersecurity, and conformity assessments."},
      {"q": "What are the penalties under the EU AI Act?", "a": "Up to 35M EUR or 7% of global turnover for prohibited AI violations; up to 15M EUR or 3% for other violations."},
      {"q": "What does the EU AI Act say about general-purpose AI models?", "a": "Special requirements for foundation/general-purpose AI models including transparency, technical documentation, copyright compliance, and additional obligations for systemic risk models."},
      {"q": "What is the NIST AI Risk Management Framework (AI RMF)?", "a": "A voluntary US framework with core functions: Govern, Map, Measure, Manage. It helps organizations address AI risks throughout the AI lifecycle."},
      {"q": "What are the NIST AI RMF core functions?", "a": "GOVERN (culture/oversight), MAP (context/risks identification), MEASURE (analyze/assess risks), MANAGE (treat/monitor risks). Each has categories and subcategories."},
      {"q": "What is the OECD AI framework?", "a": "Principles for trustworthy AI adopted by 40+ countries: inclusive growth, human-centered values, transparency, robustness/safety, and accountability. Also recommends policies for governments."},
      {"q": "What are the key ISO AI standards?", "a": "ISO 22989 (AI concepts/terminology), ISO 42001 (AI management system), and ISO 42005 (AI impact assessment). These provide international standardization for AI governance."},
      {"q": "How do intellectual property laws apply to AI?", "a": "Key issues include copyright of training data, ownership of AI-generated outputs, patent eligibility of AI inventions, and laws prohibiting or limiting use of data for AI training."},
      {"q": "What requirements exist around human oversight of AI?", "a": "Many laws and frameworks require meaningful human oversight of AI decisions, especially for high-risk systems. This includes the ability to intervene, override, or stop AI systems."},
      {"q": "What is the difference in requirements for AI providers vs deployers?", "a": "Providers (who build/supply AI) typically have more extensive obligations (design, testing, documentation). Deployers (who use AI in operations) must ensure proper use, monitoring, and compliance in their context."}
    ],
    "quiz": [
      {"q": "Under GDPR Article 22, individuals have the right to:", "options": ["A. Access all AI training data", "B. Not be subject to decisions based solely on automated processing with legal/significant effects", "C. Delete any AI model trained on their data", "D. Receive compensation for any AI decision"], "ans": "B", "exp": "Article 22 protects against purely automated decisions with legal or similarly significant effects, with limited exceptions."},
      {"q": "The EU AI Act classifies AI systems into risk levels. Which is the highest risk category?", "options": ["A. High-risk", "B. Limited-risk", "C. Prohibited (unacceptable risk)", "D. Systemic risk"], "ans": "C", "exp": "Prohibited AI practices (like social scoring by governments) are banned entirely as unacceptable risk."},
      {"q": "The NIST AI RMF core functions are:", "options": ["A. Plan, Do, Check, Act", "B. Govern, Map, Measure, Manage", "C. Identify, Protect, Detect, Respond", "D. Define, Design, Deploy, Monitor"], "ans": "B", "exp": "The four core functions of NIST AI RMF are Govern, Map, Measure, and Manage."},
      {"q": "Which law primarily addresses AI-driven discrimination in hiring?", "options": ["A. GDPR", "B. EU AI Act", "C. Nondiscrimination/employment laws", "D. Product liability laws"], "ans": "C", "exp": "Nondiscrimination laws in employment, credit, lending, housing, and insurance contexts directly address AI bias in these domains."},
      {"q": "ISO 42001 provides:", "options": ["A. AI terminology definitions", "B. An AI management system standard", "C. AI impact assessment guidance", "D. AI programming best practices"], "ans": "B", "exp": "ISO 42001 is the AI Management System standard for organizations to establish, implement, and improve AI governance."}
    ]
  },
  "III": {
    "title": "Understanding How to Govern AI Development",
    "questions": "21-25",
    "competencies": {
      "III.A": "Govern the designing and building of the AI system",
      "III.B": "Govern the collection and use of data in training and testing the AI model and system",
      "III.C": "Govern the release, monitoring and maintenance of the AI system"
    },
    "flashcards": [
      {"q": "What is the first step in governing AI design?", "a": "Define the business context and use case of the AI system, including its purpose, intended users, and expected outcomes."},
      {"q": "What is an AI impact assessment?", "a": "A structured evaluation of potential benefits and harms of an AI system before and during development, covering fairness, privacy, safety, and societal effects."},
      {"q": "What ethical considerations apply to AI design?", "a": "Purpose of AI, requirements gathering, architecture and model selection, human oversight design, data analysis, metric and threshold evaluation, stakeholder engagement, and operational controls."},
      {"q": "What is a risk mitigation hierarchy for AI?", "a": "A prioritized approach: (1) Eliminate the risk, (2) Reduce/mitigate, (3) Avoid the activity, (4) Transfer risk, (5) Accept residual risk. Higher priorities are preferred."},
      {"q": "What is stakeholder mapping in AI governance?", "a": "Identifying all parties affected by or involved with an AI system (users, subjects, developers, regulators, communities) to ensure their interests are considered."},
      {"q": "What should be documented during AI design and building?", "a": "Design decisions, risk assessments, data sources, model architecture, testing plans, compliance considerations, and stakeholder feedback to establish compliance and manage risks."},
      {"q": "What is data governance for AI?", "a": "Establishing requirements for lawful data collection/use, assessing data quality, quantity, integrity, and fit-for-purpose. Includes documenting data rights and compliance."},
      {"q": "What is data lineage?", "a": "The documented history of data: where it came from (provenance), how it was collected, processed, transformed, and used throughout the AI pipeline."},
      {"q": "What is data provenance?", "a": "The origin and history of data used in AI training, including its source, collection method, consent basis, and any transformations applied."},
      {"q": "What types of testing are needed for AI?", "a": "Unit testing, integration testing, validation testing, performance testing, security testing, bias/fairness testing, and interpretability testing."},
      {"q": "What should be documented during training and testing?", "a": "Training data details, testing methodology, validation results, identified risks, bias metrics, performance benchmarks, and compliance with requirements."},
      {"q": "What is a model card?", "a": "A standardized document describing an AI model's intended use, performance metrics, limitations, ethical considerations, and training data characteristics. Required for release readiness."},
      {"q": "What is release readiness assessment?", "a": "Evaluating whether an AI system meets all requirements for production deployment, including performance thresholds, compliance checks, and documentation completeness."},
      {"q": "What is continuous monitoring of AI systems?", "a": "Ongoing tracking of an AI system's performance, fairness, safety, and compliance after deployment, with a regular schedule for maintenance, updates, and retraining."},
      {"q": "What is model drift?", "a": "When an AI model's performance degrades over time because the real-world data it encounters changes from what it was trained on. Requires monitoring and retraining."},
      {"q": "What is data drift?", "a": "When the statistical properties of input data change over time compared to training data, potentially causing model performance degradation."},
      {"q": "What periodic assessments should be conducted on deployed AI?", "a": "Audits, red teaming exercises, threat modeling, security testing, performance reviews, and fairness evaluations to assess reliability and safety."},
      {"q": "What is AI incident management?", "a": "Processes to detect, document, investigate, and remediate AI system failures, unexpected behaviors, or harms. Includes root cause analysis and corrective actions."},
      {"q": "What transparency obligations exist post-deployment?", "a": "Public disclosures like technical documentation, instructions for deployers, and post-market monitoring plans to meet regulatory and ethical transparency requirements."},
      {"q": "Why do AI incidents occur?", "a": "Common causes include brittleness, lack of robustness, poor data quality, insufficient testing, model drift, data drift, adversarial attacks, and unforeseen use cases."}
    ],
    "quiz": [
      {"q": "The first step in governing AI system design is to:", "options": ["A. Select the algorithm", "B. Define the business context and use case", "C. Collect training data", "D. Deploy a prototype"], "ans": "B", "exp": "Before any technical decisions, you must define the business context, purpose, and use case of the AI system."},
      {"q": "Data lineage refers to:", "options": ["A. The accuracy of data", "B. The documented history and origin of data through the AI pipeline", "C. The volume of training data", "D. The speed of data processing"], "ans": "B", "exp": "Data lineage tracks where data came from, how it was processed, and how it flows through the system."},
      {"q": "Model drift occurs when:", "options": ["A. The model is retrained too often", "B. Real-world data changes from what the model was trained on, degrading performance", "C. The model becomes faster over time", "D. New features are added to the model"], "ans": "B", "exp": "Model drift happens when the environment or data distribution shifts, causing the model to perform worse than expected."},
      {"q": "A model card includes:", "options": ["A. Only the model's accuracy score", "B. Intended use, performance metrics, limitations, ethical considerations, and training data characteristics", "C. The model's source code", "D. Marketing materials for the model"], "ans": "B", "exp": "Model cards are standardized documentation covering intended use, performance, limitations, ethics, and data details."},
      {"q": "Which is the HIGHEST priority in a risk mitigation hierarchy?", "options": ["A. Accept the risk", "B. Transfer the risk", "C. Eliminate the risk", "D. Reduce the risk"], "ans": "C", "exp": "The hierarchy prioritizes: Eliminate > Reduce > Avoid > Transfer > Accept. Eliminating risk is always preferred."}
    ]
  },
  "IV": {
    "title": "Understanding How to Govern AI Deployment and Use",
    "questions": "21-25",
    "competencies": {
      "IV.A": "Evaluate key factors and risks relevant to the decision to deploy the AI system",
      "IV.B": "Perform key activities to assess the AI system",
      "IV.C": "Govern the deployment and use of the AI system"
    },
    "flashcards": [
      {"q": "What factors should be evaluated before deploying AI?", "a": "Business objectives, performance requirements, data availability, ethical considerations, workforce readiness, and the specific deployment context."},
      {"q": "What are differences in AI model types for deployment?", "a": "Classic vs. generative, proprietary vs. open source, small vs. large, language vs. multimodal. Each has different governance implications for risk, control, and compliance."},
      {"q": "What AI deployment options exist?", "a": "Cloud vs. on-premise vs. edge deployment; using the model as-is vs. with fine-tuning, retrieval augmented generation (RAG), agentic architectures, or other customization techniques."},
      {"q": "What is retrieval augmented generation (RAG)?", "a": "A technique that enhances AI responses by retrieving relevant information from external knowledge bases before generating output, improving accuracy and reducing hallucinations."},
      {"q": "What is fine-tuning in AI deployment?", "a": "Adapting a pre-trained AI model to a specific use case by training it further on domain-specific data, customizing its behavior for the deployment context."},
      {"q": "What is an agentic AI architecture?", "a": "AI systems that can autonomously plan, make decisions, and take actions to achieve goals, often using tools or interacting with other systems with varying degrees of human oversight."},
      {"q": "What should an impact assessment cover for a selected AI system?", "a": "Potential benefits and harms, affected populations, data privacy implications, fairness considerations, safety risks, and mitigation strategies specific to the deployment context."},
      {"q": "What vendor/licensing risks should be evaluated?", "a": "Key terms and risks in vendor or licensing agreements including IP ownership, liability allocation, data usage rights, service levels, and compliance obligations."},
      {"q": "What risks are unique to deploying proprietary AI models?", "a": "Increased obligations, higher potential liability, less transparency into model behavior, vendor lock-in, and greater responsibility for outcomes compared to using third-party models."},
      {"q": "What governance applies to AI deployment?", "a": "Applying policies, procedures, best practices and ethical considerations including data governance, risk management, issue management, and user training."},
      {"q": "What is post-deployment continuous monitoring?", "a": "Ongoing tracking of the deployed AI system's performance, fairness, safety, and compliance, with established schedules for maintenance, updates, and retraining."},
      {"q": "What periodic activities assess deployed AI systems?", "a": "Audits, red teaming, threat modeling, security testing, performance reviews, and fairness evaluations to ensure ongoing reliability and safety."},
      {"q": "What should post-market monitoring plans include?", "a": "Incident documentation, issue tracking, risk monitoring, performance metrics, compliance checks, user feedback collection, and escalation procedures."},
      {"q": "What are secondary or unintended AI uses?", "a": "When an AI system is used for purposes beyond its original design, creating new risks. Organizations must forecast and reduce risks of such unintended uses."},
      {"q": "What transparency obligations exist for deployed AI?", "a": "Technical documentation, instructions for use, disclosure that users are interacting with AI, limitations and known risks, and post-market monitoring plans."}
    ],
    "quiz": [
      {"q": "Before deploying an AI system, you should evaluate:", "options": ["A. Only the model accuracy", "B. Business objectives, performance, data availability, ethics, and workforce readiness", "C. Only the cost of deployment", "D. Only regulatory requirements"], "ans": "B", "exp": "Deployment evaluation covers business context, performance, data, ethics, and workforce readiness holistically."},
      {"q": "RAG (Retrieval Augmented Generation) helps AI by:", "options": ["A. Making models smaller", "B. Retrieving relevant external information before generating responses to improve accuracy", "C. Removing the need for training data", "D. Eliminating bias entirely"], "ans": "B", "exp": "RAG retrieves relevant information from knowledge bases to augment the generation process, reducing hallucinations."},
      {"q": "Red teaming in AI governance means:", "options": ["A. Painting servers red for identification", "B. Deliberately testing AI systems for vulnerabilities, failures, and harmful outputs", "C. Training the AI on red-flagged data", "D. Deploying AI only in emergency situations"], "ans": "B", "exp": "Red teaming involves adversarial testing to find weaknesses, biases, security flaws, and potential harms in AI systems."},
      {"q": "An organization deploying a third-party AI model should:", "options": ["A. Assume the vendor handles all governance", "B. Evaluate vendor agreements, conduct impact assessments, and maintain monitoring", "C. Only check the price", "D. Deploy without testing since the vendor already tested it"], "ans": "B", "exp": "Deployers retain governance responsibilities including vendor evaluation, impact assessment, and ongoing monitoring."},
      {"q": "Post-market monitoring plans should include:", "options": ["A. Only financial performance metrics", "B. Incident documentation, risk monitoring, performance metrics, compliance checks, and user feedback", "C. Only user satisfaction surveys", "D. Only model accuracy tracking"], "ans": "B", "exp": "Comprehensive post-market monitoring covers incidents, risks, performance, compliance, and feedback."}
    ]
  }
}

# ========== 8-Week Study Plan ==========
STUDY_PLAN = {
  1: {"focus": "Domain I (Foundations)", "tasks": ["Read all Domain I flashcards daily", "Take Domain I quiz", "Learn basic AI/ML terminology", "Understand why AI needs governance"]},
  2: {"focus": "Domain I (Deep Dive)", "tasks": ["Review responsible AI principles", "Study AI risks to individuals/orgs/society", "Learn stakeholder roles", "Understand AI life cycle policies"]},
  3: {"focus": "Domain II (Laws - Privacy)", "tasks": ["Study GDPR and AI intersections", "Learn about automated decision-making rights", "Understand DPIAs for AI", "Review data privacy by design"]},
  4: {"focus": "Domain II (Laws - AI-Specific)", "tasks": ["Study EU AI Act risk categories", "Learn NIST AI RMF core functions", "Review OECD AI principles", "Understand ISO AI standards"]},
  5: {"focus": "Domain III (AI Development)", "tasks": ["Study AI design governance", "Learn data governance for AI", "Understand testing types", "Review model cards and documentation"]},
  6: {"focus": "Domain III (Monitoring) + Domain IV Intro", "tasks": ["Study model/data drift", "Learn incident management", "Begin Domain IV deployment concepts", "Review deployment options (cloud/edge/RAG)"]},
  7: {"focus": "Domain IV (Deployment) + Full Review", "tasks": ["Complete Domain IV material", "Take all domain quizzes", "Review weak areas from quiz results", "Do mixed flashcard sessions"]},
  8: {"focus": "Exam Simulation + Final Review", "tasks": ["Take full mock exam (all domains)", "Review all incorrect answers", "Focus on heaviest domains (III and IV: 42-50 questions)", "Review key frameworks: EU AI Act, NIST AI RMF, OECD, ISO"]}
}

# ========== Session State Init ==========
if "quiz_scores" not in st.session_state:
  st.session_state.quiz_scores = {}
if "flashcard_index" not in st.session_state:
  st.session_state.flashcard_index = {}
if "show_answer" not in st.session_state:
  st.session_state.show_answer = {}
if "quiz_submitted" not in st.session_state:
  st.session_state.quiz_submitted = {}
if "quiz_answers" not in st.session_state:
  st.session_state.quiz_answers = {}

# ========== Sidebar ==========
st.sidebar.title("\U0001f393 AIGP Exam Prep")
st.sidebar.markdown("**IAPP AIGP Certification**")
st.sidebar.markdown("Based on BoK v2.1 (Feb 2026)")
st.sidebar.markdown("---")

exam_date = datetime.now() + timedelta(days=60)
days_left = 60
st.sidebar.metric("Days Until Exam", f"{days_left}")
st.sidebar.markdown(f"Target date: **{exam_date.strftime('%B %d, %Y')}**")
st.sidebar.markdown("---")

page = st.sidebar.radio("Navigate", ["\U0001f3e0 Home", "\U0001f4d6 Study Plan", "\U0001f4da Domain I", "\U0001f4da Domain II", "\U0001f4da Domain III", "\U0001f4da Domain IV", "\U0001f4ca Progress"])

# ========== Home Page ==========
if page == "\U0001f3e0 Home":
  st.title("\U0001f393 IAPP AIGP Exam Prep App")
  st.markdown("### Welcome! This app helps you prepare for the AIGP certification exam.")
  st.markdown("""\n**About the AIGP Exam:**
- **100 multiple-choice questions** in **2.5 hours**
- **4 Domains** covering AI governance foundations, laws/standards, development governance, and deployment governance
- **Passing score:** 300 out of 500 scaled score
- **Question distribution:** Domain I (16-20), Domain II (19-23), Domain III (21-25), Domain IV (21-25)\n""")
  st.markdown("""\n**How to Use This App:**
1. Start with the **Study Plan** to see your 8-week roadmap
2. Work through each **Domain** using flashcards and quizzes
3. Track your **Progress** across all domains
4. Domains III and IV are the heaviest (42-50 questions combined) - prioritize them\n""")
  col1, col2, col3, col4 = st.columns(4)
  for i, (key, dom) in enumerate(DOMAINS.items()):
    with [col1, col2, col3, col4][i]:
      st.metric(f"Domain {key}", dom["questions"] + " Q's")
      st.caption(dom["title"][:40] + "...")

# ========== Study Plan Page ==========
elif page == "\U0001f4d6 Study Plan":
  st.title("\U0001f4d6 8-Week Study Plan")
  st.markdown(f"**Start:** {datetime.now().strftime('%B %d, %Y')} | **Exam Target:** {exam_date.strftime('%B %d, %Y')}")
  current_week = min(max(1, (datetime.now().isocalendar()[1] % 8) + 1), 8)
  for week_num, week_data in STUDY_PLAN.items():
    icon = "\U0001f449" if week_num == current_week else "\U0001f4c5"
    with st.expander(f"{icon} Week {week_num}: {week_data['focus']}", expanded=(week_num == current_week)):
      for task in week_data["tasks"]:
        st.checkbox(task, key=f"plan_w{week_num}_{task[:20]}")
  st.markdown("---")
  st.info("**Tip:** Domains III and IV together make up 42-50 questions (nearly half the exam). Spend extra time on these in weeks 5-7.")

# ========== Domain Pages ==========
elif page.startswith("\U0001f4da Domain"):
  dom_key = page.split("Domain ")[1]
  domain = DOMAINS[dom_key]
  st.title(f"Domain {dom_key}: {domain['title']}")
  st.markdown(f"**Exam questions: {domain['questions']}**")
  st.markdown("**Competencies:**")
  for comp_id, comp_desc in domain["competencies"].items():
    st.markdown(f"- **{comp_id}:** {comp_desc}")
  tab1, tab2 = st.tabs(["\U0001f4c7 Flashcards", "\U0001f4dd Quiz"])
  # --- Flashcards ---
  with tab1:
    cards = domain["flashcards"]
    card_key = f"fc_{dom_key}"
    if card_key not in st.session_state.flashcard_index:
      st.session_state.flashcard_index[card_key] = 0
      st.session_state.show_answer[card_key] = False
    idx = st.session_state.flashcard_index[card_key]
    st.markdown(f"**Card {idx + 1} of {len(cards)}**")
    st.info(f"**Q:** {cards[idx]['q']}")
    if st.session_state.show_answer.get(card_key, False):
      st.success(f"**A:** {cards[idx]['a']}")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
      if st.button("Show Answer", key=f"show_{card_key}"):
        st.session_state.show_answer[card_key] = True
        st.rerun()
    with col2:
      if st.button("Next Card", key=f"next_{card_key}"):
        st.session_state.flashcard_index[card_key] = (idx + 1) % len(cards)
        st.session_state.show_answer[card_key] = False
        st.rerun()
    with col3:
      if st.button("Previous", key=f"prev_{card_key}"):
        st.session_state.flashcard_index[card_key] = (idx - 1) % len(cards)
        st.session_state.show_answer[card_key] = False
        st.rerun()
    with col4:
      if st.button("Shuffle", key=f"shuf_{card_key}"):
        random.shuffle(domain["flashcards"])
        st.session_state.flashcard_index[card_key] = 0
        st.session_state.show_answer[card_key] = False
        st.rerun()
    st.progress((idx + 1) / len(cards))
  # --- Quiz ---
  with tab2:
    quiz = domain["quiz"]
    quiz_key = f"quiz_{dom_key}"
    st.markdown(f"**{len(quiz)} Questions**")
    answers = {}
    for i, q in enumerate(quiz):
      st.markdown(f"**Q{i+1}: {q['q']}**")
      answers[i] = st.radio("Select:", q["options"], key=f"{quiz_key}_q{i}", index=None)
    if st.button("Submit Quiz", key=f"submit_{quiz_key}"):
      score = 0
      for i, q in enumerate(quiz):
        sel = answers.get(i, "")
        correct = [o for o in q["options"] if o.startswith(q["ans"] + ".")][0]
        if sel == correct:
          score += 1
          st.success(f"Q{i+1}: Correct!")
        else:
          st.error(f"Q{i+1}: Incorrect. Correct: {correct}")
        st.caption(f"Explanation: {q['exp']}")
      pct = int(score / len(quiz) * 100)
      st.session_state.quiz_scores[dom_key] = pct
      st.markdown(f"### Score: {score}/{len(quiz)} ({pct}%)")
      if pct >= 80:
        st.balloons()

# ========== Progress Page ==========
elif page == "\U0001f4ca Progress":
  st.title("\U0001f4ca Your Progress")
  if st.session_state.quiz_scores:
    for dom_key, pct in st.session_state.quiz_scores.items():
      st.markdown(f"**Domain {dom_key}:** {DOMAINS[dom_key]['title']}")
      st.progress(pct / 100)
      st.markdown(f"{pct}%")
    avg = sum(st.session_state.quiz_scores.values()) / len(st.session_state.quiz_scores)
    st.markdown(f"### Overall Average: {avg:.0f}%")
    if avg >= 80:
      st.success("You are on track for passing!")
    elif avg >= 60:
      st.warning("Getting there - keep studying weak domains.")
    else:
      st.error("More study needed. Focus on domains with lowest scores.")
  else:
    st.info("No quiz scores yet. Take quizzes in each domain to track progress.")
  st.markdown("---")
  st.markdown("**Exam Breakdown:**")
  for key, dom in DOMAINS.items():
    st.markdown(f"- Domain {key}: {dom['title']} ({dom['questions']} questions)")
  st.markdown("**Total: ~80 questions across 4 domains (out of 100 on the exam)**")
