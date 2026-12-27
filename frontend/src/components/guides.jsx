import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { useI18n } from '../i18n/index.jsx';
import { api } from '../lib/api.js';
import { useSite } from '../lib/site.jsx';
import { Faq } from './ui.jsx';
import { RichText } from './widgets.jsx';

/** The long text of a page, with its questions. The texts are in backend/app/guide_data.py. */
export function Guide({ name }) {
  const { tr } = useI18n();
  const [guide, setGuide] = useState(null);

  useEffect(() => {
    let active = true;
    api
      .get(`/api/public/guides/${name}`)
      .then((data) => active && setGuide(data))
      .catch(() => { /* the rest of the page works without it */ });
    return () => {
      active = false;
    };
  }, [name]);

  if (!guide) return null;
  return (
    <section className="section--tight" style={{ paddingTop: 0 }}>
      <div className="container" style={{ maxWidth: 860 }}>
        <RichText text={tr(guide, 'body')} />
        {guide.faqs.length ? (
          <div style={{ marginTop: 36 }}>
            <Faq items={guide.faqs} />
          </div>
        ) : null}
      </div>
    </section>
  );
}

/** Links to the trade pages: a block on a page, or one line in the footer (`plain`). */
export function TradeLinks({ skip = '', plain = false }) {
  const { t, tr, link } = useI18n();
  const { trades = [] } = useSite();
  const shown = trades.filter((trade) => trade.slug !== skip);
  if (!shown.length) return null;
  if (plain) {
    return (
      <nav className="footer-trades" aria-label={t('trades.title')}>
        {shown.map((trade) => (
          <Link key={trade.slug} to={link(`/trades/${trade.slug}`)}>{tr(trade, 'name')}</Link>
        ))}
      </nav>
    );
  }
  return (
    <section className="section--tight" style={{ paddingTop: 0 }}>
      <div className="container">
        <h2 className="h3" style={{ marginBottom: 18 }}>{skip ? t('trades.other') : t('trades.title')}</h2>
        <div className="chips">
          {shown.map((trade) => (
            <Link key={trade.slug} className="chip" to={link(`/trades/${trade.slug}`)}>{tr(trade, 'name')}</Link>
          ))}
        </div>
      </div>
    </section>
  );
}
