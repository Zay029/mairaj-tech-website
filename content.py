"""Page copy for the Mairaj Tech site. HTML strings; {WA(...)} links are added by build.py.
Nothing here invents clients, years in business, prices or results - only what the original site
already said, plus plain-language explanations of the services."""

SERVICES = [
    dict(
        slug="software-development", name="Software Development", icon="⌘", num="01",
        short="Custom business software built around your workflows, teams and goals.",
        cta="Discuss a solution",
        title="Custom Software Development in Pakistan | Mairaj Tech",
        desc="Custom business software built around your workflows: management systems, dashboards, automation and internal tools. Mairaj Tech is a software house in Pakistan.",
        h1="Custom software development <em>built around your business.</em>",
        lead="Off-the-shelf tools rarely match the way your team really works. Mairaj Tech designs and builds custom software that fits your workflows, replaces spreadsheets and manual paperwork, and gives you one reliable place for your data.",
        intro=[
            "We start by understanding how your business runs day to day: who enters information, who approves it, which reports you depend on and where time is lost. Only then do we plan the software, so that what we build solves a real problem instead of adding another screen to learn.",
            "Our team brings design, development and business understanding together. Whether you are starting from scratch or improving a system you already use, we turn complex requirements into clear, workable software that your staff can adopt quickly.",
        ],
        builds=["Management and back-office systems", "Management dashboards and reporting", "Workflow and approval automation", "Inventory, orders and stock control", "Customer and supplier records (CRM)", "Internal tools that replace spreadsheets", "Integrations between the systems you already use", "Upgrades and redesigns of existing software"],
        cards=[
            ("Fits your process", "Screens, fields and approvals follow your real workflow, not a generic template."),
            ("One source of truth", "Information lives in one system, so teams stop re-typing data and chasing versions."),
            ("Room to grow", "We plan the structure so new modules and users can be added as the business grows."),
        ],
        faqs=[
            ("What kind of software can Mairaj Tech build?", "We build custom business software such as management systems, dashboards, inventory and order tools, workflow automation and internal applications. If a process runs on spreadsheets or paper today, it is a good candidate."),
            ("How long does a custom software project take?", "It depends on the scope. After an initial discussion we break the work into stages and give you a timeline for each, so you can see progress and adjust priorities as we go."),
            ("Can you improve or replace software we already use?", "Yes. We can review an existing system, keep what works and rebuild or extend the parts that slow your team down."),
            ("How do we get started?", "Message us on WhatsApp or use the contact page. Tell us what you are trying to achieve, and we will come back with questions and a suggested approach."),
        ],
        related=["web-development", "erp-solutions", "mobile-app-development"],
        wa="Software Development",
    ),
    dict(
        slug="web-development", name="Web Development", icon="◈", num="02",
        short="Fast, responsive and engaging websites that make your brand stand out.",
        cta="Build your website",
        title="Website Development in Pakistan | Mairaj Tech",
        desc="Fast, mobile-friendly business websites built to be found on Google and to turn visitors into enquiries. Web development by Mairaj Tech, Pakistan.",
        h1="Website development <em>that brings in enquiries.</em>",
        lead="Your website should do more than look good. Mairaj Tech builds fast, responsive websites that are structured for search engines, easy for visitors to use and designed to turn a visit into a phone call or WhatsApp message.",
        intro=[
            "A website that is slow, hard to use on a phone or invisible on Google costs you customers every day. We build every page with speed, clear structure and search visibility in mind: clean HTML, optimised images, sensible headings, descriptive page titles and fast loading on mobile networks.",
            "We also think about what happens after the click. Clear calls to action, a simple contact route and content that answers your customers' real questions help the right visitors get in touch.",
        ],
        builds=["Business and company websites", "Landing pages for services and campaigns", "E-commerce and online ordering sites", "Portfolio and case-study pages", "Search-friendly page structure and metadata", "Mobile-first, responsive layouts", "Speed and Core Web Vitals optimisation", "Redesigns of slow or outdated websites"],
        cards=[
            ("Built for speed", "Optimised images, lean code and fonts served from your own site keep pages quick on mobile data."),
            ("Search-ready", "Titles, descriptions, headings, structured data and a sitemap are part of the build, not an afterthought."),
            ("Made to convert", "Every page points visitors to one clear next step, such as calling or messaging you."),
        ],
        faqs=[
            ("Will my new website rank on Google?", "No one can honestly guarantee rankings. What we can do is build a technically sound, fast, well-structured site with useful content, which is the foundation search engines need. Rankings then depend on competition, content and links over time."),
            ("Do you build online stores?", "Yes. We build e-commerce and online ordering websites alongside standard business sites."),
            ("Will the website work on mobile phones?", "Yes. Every site we build is responsive and tested on small screens first, because most visitors arrive on a phone."),
            ("Can you redesign my existing website?", "Yes. We can rebuild a slow or outdated site, keep the content that works and improve structure, speed and search visibility."),
        ],
        related=["software-development", "mobile-app-development", "erp-solutions"],
        wa="Web Development",
    ),
    dict(
        slug="mobile-app-development", name="Mobile Applications", icon="▣", num="03",
        short="User-friendly mobile experiences that keep your services within reach.",
        cta="Create an app",
        title="Mobile App Development in Pakistan | Mairaj Tech",
        desc="User-friendly mobile applications for customers and staff, from idea and design to launch and support. Mobile app development by Mairaj Tech in Pakistan.",
        h1="Mobile app development <em>for the people you serve.</em>",
        lead="Mairaj Tech builds user-friendly mobile applications that put your services in your customers' and staff members' pockets, from the first idea through design, development, testing and launch.",
        intro=[
            "A good app does one job well. We help you decide what the first version should include, design screens that are simple to use, and build an app that is reliable on everyday phones and connections.",
            "Apps often work best when they are connected to a back-office system. If your team needs dashboards, records or approvals behind the app, we can build both sides together so data flows without manual re-entry.",
        ],
        builds=["Customer-facing service and ordering apps", "Staff and field-team apps", "Apps connected to your ERP or management system", "Booking, tracking and notification features", "Simple, clear interface design", "Testing on real devices", "Launch support", "Updates and ongoing improvements"],
        cards=[
            ("Simple by design", "Clear screens and short journeys so people can finish what they came to do."),
            ("Connected to your data", "Apps can share data with your website or business system instead of living on their own."),
            ("Supported after launch", "We plan for updates and fixes, not just the first release."),
        ],
        faqs=[
            ("Which platforms do you build mobile apps for?", "We recommend the platform after discussing who will use the app and what your budget is. Tell us about your users and we will suggest the best starting point."),
            ("Can the app connect to our existing system?", "Often yes. We can connect an app to a website or business system so that orders, records and reports stay in one place."),
            ("Do you help after the app is launched?", "Yes. We plan for launch support and later updates as part of the project."),
            ("How do I get a quote?", "Share your idea on WhatsApp or the contact page. We will ask a few questions about users, features and timing, then suggest a scope."),
        ],
        related=["web-development", "software-development", "erp-solutions"],
        wa="Mobile Applications",
    ),
    dict(
        slug="erp-solutions", name="ERP Solutions", icon="⌗", num="04",
        short="Connected systems for inventory, accounts, HR, operations and reporting.",
        cta="Streamline operations",
        title="ERP Software Development in Pakistan | Mairaj Tech",
        desc="Custom ERP systems for inventory, accounts, HR, operations and reporting, with a focus on manufacturing and apparel. ERP development by Mairaj Tech, Pakistan.",
        h1="ERP software development <em>for factories and growing businesses.</em>",
        lead="When inventory, purchasing, maintenance, people and reports live in different files, decisions slow down. Mairaj Tech builds connected ERP systems that bring your operations into one dashboard, with a focus on industrial and apparel workflows.",
        intro=[
            "An ERP system is only useful if it matches how your departments actually work. We build around your processes and give each team the screens it needs, while managers get one view of the whole operation.",
            "Our featured project is a Machine Management ERP for sewing machine, apparel and manufacturing operations. It covers machine assets, spare parts stock, suppliers, preventive maintenance, job cards, breakdowns and quality inspections in a single system. You can read the full overview on the case study page.",
        ],
        builds=["Inventory and spare-parts stock in and out", "Suppliers and purchasing", "Accounts and financial records", "HR, employees and attendance records", "Preventive maintenance and job cards", "Quality assurance and corrective actions", "Management dashboards and reports", "User roles, permissions and system administration"],
        cards=[
            ("Connected modules", "Stock, purchasing, maintenance and reports share the same data."),
            ("Industry-aware", "Built with factory floors in mind, including machine and maintenance workflows, not only office tasks."),
            ("Clear reporting", "Dashboards and reports show what needs attention without manual compilation."),
        ],
        faqs=[
            ("What is an ERP system?", "ERP stands for enterprise resource planning. It is software that connects areas such as inventory, purchasing, accounts, HR, maintenance and reporting so the whole business works from the same information."),
            ("Do you build ERP systems for factories?", "Yes. Our Machine Management ERP is designed for apparel and manufacturing operations, covering machine assets, spare parts, maintenance and quality assurance."),
            ("Can an ERP be built for only the modules we need?", "Yes. We can begin with the modules that solve your most urgent problems, such as inventory or maintenance, and add others over time."),
            ("Can you customise an ERP for our industry?", "Yes. We shape the system around your processes. Apparel, leather, sportswear, textile and industrial machinery are the industries we focus on."),
        ],
        related=["software-development", "mobile-app-development", "web-development"],
        wa="ERP Solutions",
    ),
]

INDUSTRIES = [
    ("Apparel &amp; Garments", "Production support systems, machine management, inventory and workflow tools.",
     "Garment factories depend on machines running and materials arriving on time. We build systems that track machine assets and maintenance, manage stock of parts and trims, and give supervisors a clear view of what needs attention."),
    ("Leather &amp; Gloves", "Factory operations, stock control, quality tracking and customized ERP solutions.",
     "Leather and glove manufacturers need to follow materials through cutting, stitching and finishing. We build stock control, quality tracking and reporting tools around your own production steps."),
    ("Sportswear &amp; Textiles", "Business dashboards, process tracking and connected management applications.",
     "Sportswear and textile businesses juggle orders, production and suppliers. We create dashboards and connected applications that bring order, process and supplier information together."),
    ("Industrial Machinery", "Machine assets, preventive maintenance, breakdown records and spare parts management.",
     "Where machines drive output, downtime is expensive. We build registries for machine assets, preventive maintenance schedules, breakdown records, job cards and spare-parts management."),
]

ERP_MODULES = [
    "Machine &amp; asset registry", "Spare parts stock in / out", "Suppliers &amp; purchasing", "Preventive maintenance plans",
    "Job cards &amp; breakdowns", "QA inspections &amp; corrective actions", "Employees &amp; reports", "Dashboard &amp; system administration",
]

PROCESS = [
    ("Understand", "We listen, ask the right questions and define what success looks like."),
    ("Plan &amp; Design", "We map the solution and create a practical plan before development."),
    ("Build &amp; Test", "We develop, review and refine with quality and usability in mind."),
    ("Launch &amp; Support", "We help you launch confidently and plan for what comes next."),
]

HOME_FAQS = [
    ("What does Mairaj Tech do?", "Mairaj Tech is a software house in Pakistan. We design and build custom software, websites, mobile applications and ERP systems for businesses that want better control over their operations and a stronger digital presence."),
    ("Do you build ERP systems for manufacturing and apparel businesses?", "Yes. Our featured project is a Machine Management ERP for apparel and manufacturing operations, covering machine assets, spare parts, maintenance, breakdowns and quality assurance."),
    ("Can you improve a system or website we already have?", "Yes. Whether you are starting from scratch or improving an existing system, we help turn complex requirements into clear, workable solutions."),
    ("How can I contact Mairaj Tech?", "Call 0321-6161861 or message us on WhatsApp. You can also use the form on our contact page to describe your project."),
]
