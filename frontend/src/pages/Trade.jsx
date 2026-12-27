import { useEffect, useState } from 'react';
import { Link, useParams } from 'react-router-dom';
import { ArrowRight } from 'lucide-react';
import { useI18n, usePageMeta } from '../i18n/index.jsx';
import { api } from '../lib/api.js';
import { ApplyForm, MessageForm } from '../components/forms.jsx';
import { TradeLinks } from '../components/guides.jsx';
import { Empty, Loading, PageHead } from '../components/ui.jsx';
import { RichText } from '../components/widgets.jsx';

/** One trade: for employers in Russian, for candidates in English. */
export default function Trade() {
  const { slug } = useParams();
  const { t, tr, link, lang } = useI18n();
  const [trade, setTrade] = useState(null);
  const [missing, setMissing] = useState(false);

  useEffect(() => {
    let active = true;
    setTrade(null);
    setMissing(false);
    api
      .get(`/api/public/trades/${encodeURIComponent(slug)}`)
      .then((data) => active && setTrade(data))
      .catch(() => active && setMissing(true));
    return () => {
      active = false;
    };
  }, [slug]);

  usePageMeta(trade ? tr(trade, 'h1') : t('trades.title'), trade ? tr(trade, 'lead') : '');

  if (missing) {
    return (
      <section className="section">
        <div className="container"><Empty title={t('trades.not_found')} /></div>
      </section>
    );
  }
  if (!trade) return <Loading />;

  return (
    <>
      <PageHead eyebrow={tr(trade, 'name')} title={tr(trade, 'h1')} lead={tr(trade, 'lead')} />
      <section className="section--tight">
        <div className="container detail">
          <div>
            <RichText text={tr(trade, 'body')} />
            <p style={{ marginTop: 32 }}>
              <Link className="btn btn--outline" to={link(lang === 'ru' ? '/visa' : '/jobs')}>
                {t('trades.vacancies')}
                <ArrowRight />
              </Link>
            </p>
          </div>
          <aside className="detail__aside">
            <div className="panel">
              <h2 className="h3">{t('trades.form_title')}</h2>
              {lang === 'ru' ? <MessageForm type="employer" /> : <ApplyForm />}
            </div>
          </aside>
        </div>
      </section>
      <TradeLinks skip={trade.slug} />
    </>
  );
}
