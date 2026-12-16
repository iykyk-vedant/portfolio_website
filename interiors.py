"""Original content for Vedant's portfolio interior pages."""

from html import escape

GITHUB = 'https://github.com/iykyk-vedant'
GERRIT = 'https://gerrit.wikimedia.org/r/dashboard/Iyiyk-vedant'
NIVASA = 'https://ethglobal.com/showcase/nivasa-byhq9'
ATOMIC = 'https://github.com/CMPN-CODECELL/Syrus7_Local_Claude'
AWS = 'https://github.com/iykyk-vedant/AWS-AFH'
EMAIL = 'mailto:vedantgharat.047865@gmail.com'


def link(url, label):
    return f'<a class="pill" href="{escape(url, quote=True)}">{escape(label)} <span aria-hidden="true">↗</span></a>'


def card(label, title, body, links=()):
    return (
        f'<article class="card"><p class="eyebrow">{escape(label)}</p>'
        f'<h2>{escape(title)}</h2><p>{escape(body)}</p>'
        + ('<p>' + ' '.join(link(*item) for item in links) + '</p>' if links else '')
        + '</article>'
    )


def page(label, title, intro, *cards):
    return (
        f'<section class="pagehead"><p class="eyebrow">{escape(label)}</p>'
        f'<h1>{escape(title)}</h1><p>{escape(intro)}</p></section>'
        '<section class="grid" aria-label="Page details">' + ''.join(cards) + '</section>'
    )


PAGES = {
    '/about': ('About', page(
        '01 / Background', 'About me',
        'I’m Vedant Gharat, a third-year B.Tech Information Technology student at VESIT in Mumbai. I like building software that makes everyday work easier.',
        card('01 / Industry', 'Software people use',
             'At Electrolyte Solutions, I helped build and deploy a repair-tracking tool. Digitizing the workflow cut tag entry from 160 seconds to 40 seconds.'),
        card('02 / Open source', 'Working in existing codebases',
             'Two of my WDAudioLex patches were merged through Wikimedia Gerrit: a privacy page and a language filter for the contributions page.',
             [(GERRIT, 'Browse my Gerrit work')]),
        card('03 / Engineering', 'From implementation to deployment',
             'I work with React, Next.js, TypeScript, PostgreSQL and Docker. Projects with Go and Hyperledger Fabric gave me a chance to work outside my usual stack.'),
        card('04 / Teamwork', 'Helping newcomers get started',
             'I served as a class representative and helped run a VESIT technology onboarding event for first-year students.'),
    )),
    '/works': ('Works', page(
        '02 / Selected projects', 'What I’ve built',
        'A mix of hackathon prototypes, developer tools and contributions to existing projects.',
        card('01 / Verification', 'NIVASA',
             'A solo property-record verification project that won second place in the Hedera bounty at ETHGlobal Mumbai.',
             [('/works/nivasa', 'Case study')]),
        card('02 / Distributed systems', 'AtomicBridge',
             'A Go and Hyperledger Fabric prototype for cross-border settlement between Indian rupees and Singapore dollars.',
             [('/works/atomicbridge', 'Case study')]),
        card('03 / Cloud engineering', 'Amaze on Work',
             'An AWS hackathon project that organizes incident context and tests proposed fixes in isolated Docker containers.',
             [(AWS, 'GitHub source')]),
        card('04 / Open source', 'WDAudioLex',
             'Merged privacy-page and language-filter patches through Wikimedia’s Gerrit review workflow.',
             [(GERRIT, 'Review history')]),
    )),
    '/service': ('Services', page(
        '03 / Collaboration', 'What I can help with',
        'I’m interested in engineering internships and open-source projects where I can contribute across implementation, testing and deployment.',
        card('01 / Frontend', 'Interfaces and workflows',
             'Build React and Next.js interfaces for forms, dashboards and projects that need more than a static page.'),
        card('02 / Backend', 'APIs and data',
             'Connect application workflows to APIs and PostgreSQL, with careful validation and clear error handling.'),
        card('03 / Reliability', 'Deployment and maintenance',
             'Work on Docker and GitHub Actions workflows, deployment documentation and fixes that make a project easier to maintain.'),
        card('04 / Open source', 'Contributor experience',
             'Take on focused UI, documentation and onboarding changes and make them straightforward for maintainers to review.',
             [('/contact', 'Get in touch')]),
    )),
    '/articles': ('Articles', page(
        '04 / Writing', 'Notes from building',
        'Conversation starters on engineering work I’ve done. There’s no separate blog feed in this version.',
        card('Field project', 'Making repair tag entry faster',
             'Moving handwritten forms into a repair-tracking workflow made the biggest difference at the point of entry: staff went from 160 seconds per tag to 40.'),
        card('Open-source review', 'Two focused Wikimedia patches',
             'The privacy page and language filter were separate changes, each with a clear purpose. Keeping that scope small made it easier to explain what I verified during review.',
             [(GERRIT, 'See the public reviews')]),
        card('Project notes', 'When do both sides of a payment settle?',
             'With AtomicBridge, the hard part wasn’t just representing a payment. We had to decide when both sides were allowed to settle and who could see the underlying details.',
             [('/works/atomicbridge', 'Read the case study')]),
    )),
    '/collection': ('Collection', page(
        '05 / Bookmarks', 'Things worth exploring',
        'Open-source projects and documentation that connect to my work.',
        card('01 / Platform', 'Hyperledger Fabric',
             'Start here for chaincode, endorsement policies and private data collections.',
             [('https://hyperledger-fabric.readthedocs.io/', 'Fabric documentation')]),
        card('02 / Tooling', 'Wikimedia Codex',
             'The design system behind Wikimedia components, with patterns and guidance for contributors.',
             [('https://doc.wikimedia.org/codex/latest/', 'Codex documentation')]),
        card('03 / Infrastructure', 'Meshery',
             'A cloud-native project for designing and operating infrastructure.',
             [('https://docs.meshery.io/', 'Meshery documentation')]),
        card('04 / Supply-chain security', 'gittuf',
             'A way to apply security policy to a Git repository independently of where it’s hosted.',
             [('https://github.com/gittuf/gittuf', 'Project repository')]),
    )),
    '/contact': ('Contact', page(
        '06 / Contact', 'Let’s talk',
        'Reach out about engineering internships, open-source work or a project you think we’d enjoy building together.',
        card('Email', 'Start a conversation',
             'Tell me a bit about your project, what you’re looking for and when you’d like to get started.',
             [(EMAIL, 'Email Vedant')]),
        card('Open source', 'Find me on GitHub and Gerrit',
             'Browse projects and patches, or start a discussion in the relevant project.',
             [(GITHUB, 'GitHub'), (GERRIT, 'Wikimedia Gerrit')]),
    )),
    '/sponsor': ('Support', page(
        '07 / Support', 'Support the work',
        'There’s no paid sponsorship or donation checkout on this site.',
        card('Get involved', 'Feedback is welcome',
             'Try a project, report a problem or share what you’d like to see improved.',
             [(GITHUB, 'Browse on GitHub')]),
        card('Collaborate', 'Have something in mind?',
             'I’m interested in hearing from maintainers and teams working on useful software.',
             [('/contact', 'Get in touch')]),
    )),
    '/visitors': ('Visitors', page(
        '08 / Visitors', 'Thanks for stopping by',
        'This portfolio doesn’t collect or display a visitor count.',
        card('Keep exploring', 'See what I’ve been working on',
             'Explore the projects, public reviews and tools that show how I approach engineering.',
             [('/works', 'Browse projects'), ('/about', 'About me')]),
    )),
    '/works/nivasa': ('NIVASA', page(
        'Case study / ETHGlobal Mumbai', 'NIVASA',
        'A solo prototype for property-record verification, recognized with second place in the Hedera bounty.',
        card('01 / Problem', 'Checking a property record',
             'I wanted to make it easier to verify that a record matches what was previously registered, rather than trusting the document at face value.'),
        card('02 / Outcome', 'Prototype and showcase',
             'I built NIVASA for ETHGlobal Mumbai. The public showcase records the project and its submission.',
             [(NIVASA, 'ETHGlobal showcase'), ('/works', 'All projects')]),
    )),
    '/works/atomicbridge': ('AtomicBridge', page(
        'Case study / Syrus 7.0', 'AtomicBridge',
        'A team prototype for cross-border payment settlement using Go and Hyperledger Fabric.',
        card('01 / Settlement', 'One trade, two currencies',
             'AtomicBridge explored a payment-versus-payment workflow for Indian rupees and Singapore dollars. Both legs are designed to settle together rather than leaving one side exposed.'),
        card('02 / Policy', 'Approvals and data boundaries',
             'The prototype used Fabric endorsement policies to define which organizations must approve a transaction and private data collections to limit who can see sensitive details.',
             [(ATOMIC, 'GitHub source'), ('/works', 'All projects')]),
    )),
}
