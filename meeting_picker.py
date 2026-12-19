"""Meeting request interface for the portfolio contact page."""
from html import escape
from contact_links import EMAIL, MAILTO

def meeting_picker():
    return f"""
<section class="pf-meeting" id="meeting" data-meeting-picker data-email="{escape(EMAIL)}" aria-labelledby="meeting-title" hidden>
  <div class="pf-mt-profile">
    <img src="/assets/vedant-avatar.webp" width="52" height="52" alt="">
    <p class="pf-mt-name">Vedant Gharat</p>
    <h2 id="meeting-title">Let's connect</h2>
    <p>Chat about projects, opportunities, or working together.</p>
    <div class="pf-mt-meta"><span aria-hidden="true">◷</span><div class="pf-mt-toggle" role="group" aria-label="Meeting length"><button type="button" data-mt-length="30" aria-pressed="true">30</button><button type="button" data-mt-length="60" aria-pressed="false">60</button></div> min</div>
    <p class="pf-mt-meta"><span aria-hidden="true">◉</span> Asia/Kolkata (IST)</p>
    <p class="pf-mt-note">Choose a preferred time and email me. I’ll confirm the time and share a meeting link if it works.</p>
  </div>
  <div class="pf-mt-month">
    <div class="pf-mt-heading">
      <h3 data-mt-month aria-live="polite"></h3>
      <div class="pf-mt-nav"><button type="button" data-mt-nav="-1" aria-label="Previous month">‹</button><button type="button" data-mt-nav="1" aria-label="Next month">›</button></div>
    </div>
    <div class="pf-mt-weekdays" aria-hidden="true"><span>Sun</span><span>Mon</span><span>Tue</span><span>Wed</span><span>Thu</span><span>Fri</span><span>Sat</span></div>
    <div class="pf-mt-days" data-mt-days role="group" aria-label="Choose a date"></div>
  </div>
  <div class="pf-mt-times">
    <div class="pf-mt-heading"><h3 data-mt-date aria-live="polite"></h3><div class="pf-mt-toggle" role="group" aria-label="Time format"><button type="button" data-mt-clock="12" aria-pressed="true">12h</button><button type="button" data-mt-clock="24" aria-pressed="false">24h</button></div></div>
    <p class="pf-mt-note">Suggested times, not live availability.</p>
    <div class="pf-mt-slots" data-mt-slots role="group" aria-label="Suggested start times"></div>
    <p class="pf-mt-choice" data-mt-choice aria-live="polite">Choose a time to continue.</p>
    <a class="pf-mt-submit" data-mt-submit href="{MAILTO}" hidden>Email request ↗</a>
  </div>
</section>
"""
