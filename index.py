import React, { useState, useEffect, useMemo } from 'react';
import {
  Phone,
  MapPin,
  Clock,
  ShieldCheck,
  Search,
  SlidersHorizontal,
  X,
  ChevronLeft,
  ArrowUpRight,
  CheckCircle2,
  Car,
  RefreshCw,
  CreditCard,
  BadgeDollarSign,
  Calendar,
  Gauge,
  Fuel,
  Settings2,
  Sparkles,
  Menu,
  ExternalLink,
  Award,
  FileCheck2
} from 'lucide-react';

// ============================================================================
// 1. КОНФИГУРАЦИЯ САЙТА (Аналог lib/site-config.ts)
// ============================================================================
const SITE_CONFIG = {
  name: 'LUXE AUTO 09',
  tagline: 'Автомобили, которые выбирают с уверенностью',
  city: 'Караганда',
  country: 'Казахстан',
  address: 'Казахстан, город Караганда, улица Таттимбета, 709',
  shortAddress: 'г. Караганда, ул. Таттимбета, 709',
  workingHours: 'Ежедневно с 09:00 до 20:00',
  whatsappPhoneDisplay: '+7 778 989 98 89',
  whatsappNumberClean: '77789899889',
  whatsappBaseUrl: 'https://wa.me/77789899889',
  instagramUrl: 'https://www.instagram.com/luxeauto09/',
  instagramHandle: '@luxeauto09',
  mapEmbedUrl:
    'https://www.openstreetmap.org/export/embed.html?bbox=73.1280%2C49.7760%2C73.1680%2C49.7960&layer=mapnik&marker=49.7860%2C73.1480',
  googleMapsDirectUrl:
    'https://www.google.com/maps/search/?api=1&query=Караганда+улица+Таттимбета+709'
};

// ============================================================================
// 2. БАЗА ДАННЫХ АВТОМОБИЛЕЙ (Аналог data/cars.ts)
// Массив пуст: выдуманные машины не добавляются.
// Чтобы добавить реальные автомобили из Instagram @luxeauto09, добавьте объекты:
// {
//   id: 'camry-2022',
//   brand: 'Toyota',
//   model: 'Camry',
//   year: 2022,
//   price: 12000000,
//   mileage: 45000,
//   engine: '2.5 л / Бензин',
//   transmission: 'Автомат',
//   bodyType: 'Седан',
//   drive: 'Передний',
//   color: 'Чёрный',
//   description: 'Реальное описание автомобиля.'
// }
// ============================================================================
const INITIAL_CARS = [];

// ============================================================================
// 3. УТИЛИТЫ (Форматирование и WhatsApp Click-to-Chat)
// ============================================================================
const formatPrice = (price) => {
  if (typeof price !== 'number' || Number.isNaN(price)) return 'По запросу';
  return new Intl.NumberFormat('ru-KZ').format(price);
};

const formatMileage = (mileage) => {
  if (typeof mileage !== 'number' || Number.isNaN(mileage)) return 'Не указан';
  return `${new Intl.NumberFormat('ru-KZ').format(mileage)} км`;
};

const buildWhatsAppLink = (message) => {
  const encoded = encodeURIComponent(message);
  return `${SITE_CONFIG.whatsappBaseUrl}?text=${encoded}`;
};

const buildCarInquiryWhatsAppLink = (car) => {
  const formattedPrice = formatPrice(car.price);
  const message = `Здравствуйте! Меня интересует автомобиль ${car.brand} ${car.model} ${car.year} года стоимостью ${formattedPrice} ₸. Хотел бы узнать подробнее о покупке.`;
  return buildWhatsAppLink(message);
};

// ============================================================================
// 4. ВЕКТОРНЫЕ ИКОНКИ БРЕНДОВ (WhatsApp и Instagram)
// ============================================================================
const WhatsAppIcon = ({ className = 'w-5 h-5' }) => (
  <svg
    viewBox="0 0 24 24"
    fill="currentColor"
    className={className}
    aria-hidden="true"
  >
    <path d="M12.031 2c-5.516 0-9.969 4.453-9.969 9.969 0 1.758.459 3.473 1.332 4.986L2 22l5.207-1.365a9.932 9.932 0 0 0 4.824 1.246h.004c5.515 0 9.969-4.453 9.969-9.969A9.914 9.914 0 0 0 19.08 4.92 9.904 9.904 0 0 0 12.031 2zm5.822 14.269c-.246.693-1.428 1.326-1.994 1.41-.514.076-1.164.109-1.879-.118-.434-.138-.99-.322-1.703-.63-2.996-1.294-4.953-4.312-5.103-4.512-.149-.199-1.219-1.622-1.219-3.094 0-1.472.771-2.195 1.045-2.495.274-.299.598-.374.797-.374.199 0 .399.002.573.01.184.009.43-.07.673.514.249.598.847 2.071.922 2.221.075.15.125.324.025.524-.1.199-.149.324-.299.499-.15.174-.315.389-.449.523-.15.149-.306.311-.131.611.174.299.774 1.277 1.662 2.069 1.142 1.018 2.104 1.334 2.403 1.483.299.15.474.125.648-.075.175-.199.748-.872.947-1.172.2-.299.399-.249.673-.15.274.1 1.744.823 2.043.972.299.15.498.224.573.349.075.125.075.723-.171 1.416z" />
  </svg>
);

const InstagramIcon = ({ className = 'w-5 h-5' }) => (
  <svg
    viewBox="0 0 24 24"
    fill="none"
    stroke="currentColor"
    strokeWidth="2"
    strokeLinecap="round"
    strokeLinejoin="round"
    className={className}
    aria-hidden="true"
  >
    <rect width="20" height="20" x="2" y="2" rx="5" ry="5" />
    <path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z" />
    <line x1="17.5" x2="17.51" y1="6.5" y2="6.5" />
  </svg>
);

// ============================================================================
// 5. КОМПОНЕНТ: БЛОК «КАТАЛОГ ОБНОВЛЯЕТСЯ» (Когда реальных авто пока нет)
// ============================================================================
const EmptyCatalogState = ({ isFiltered = false, onResetFilters }) => {
  if (isFiltered) {
    return (
      <div className="rounded-3xl border border-zinc-700/80 bg-zinc-900 p-8 sm:p-12 text-center shadow-2xl">
        <div className="mx-auto mb-5 w-16 h-16 rounded-2xl bg-zinc-800 border border-zinc-700 flex items-center justify-center text-[#D4AF37]">
          <Search className="w-7 h-7" />
        </div>
        <h3 className="text-2xl font-bold text-white mb-3">
          По выбранным параметрам автомобилей не найдено
        </h3>
        <p className="text-zinc-300 max-w-lg mx-auto mb-8 leading-relaxed">
          Попробуйте изменить фильтры поиска или свяжитесь с нашим менеджером в WhatsApp — мы подберём автомобиль под ваш бюджет.
        </p>
        <div className="flex flex-col sm:flex-row items-center justify-center gap-4">
          <button
            onClick={onResetFilters}
            className="w-full sm:w-auto px-6 py-3.5 rounded-xl bg-zinc-800 hover:bg-zinc-700 text-white font-semibold transition-colors border border-zinc-600"
          >
            Сбросить фильтры
          </button>
          <a
            href={buildWhatsAppLink(
              'Здравствуйте! Подскажите, пожалуйста, какие автомобили сейчас есть в наличии в LUXE AUTO 09?'
            )}
            target="_blank"
            rel="noopener noreferrer"
            className="w-full sm:w-auto inline-flex items-center justify-center gap-2.5 px-6 py-3.5 rounded-xl bg-[#D4AF37] hover:bg-[#E5C158] text-zinc-950 font-bold transition-colors"
          >
            <WhatsAppIcon className="w-5 h-5" />
            Уточнить наличие в WhatsApp
          </a>
        </div>
      </div>
    );
  }

  return (
    <div className="relative overflow-hidden rounded-3xl border border-[#D4AF37]/40 bg-zinc-900 p-8 sm:p-14 text-center shadow-2xl">
      <div className="relative z-10 max-w-2xl mx-auto">
        <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-[#D4AF37]/15 border border-[#D4AF37]/40 text-[#E5C158] text-xs font-bold uppercase tracking-widest mb-6">
          <Sparkles className="w-3.5 h-3.5" />
          Актуальная витрина шоурума
        </div>

        <h3 className="text-3xl sm:text-4xl font-bold text-white tracking-tight mb-4">
          Каталог обновляется
        </h3>

        <p className="text-zinc-200 text-base sm:text-lg leading-relaxed mb-8">
          Мы публикуем только проверенные автомобили, находящиеся в нашем автосалоне в Караганде. Актуальные поступления и свежие обзоры доступны в нашем официальном Instagram и по запросу в WhatsApp.
        </p>

        <div className="flex flex-col sm:flex-row items-center justify-center gap-4">
          <a
            href={buildWhatsAppLink(
              'Здравствуйте! Подскажите, пожалуйста, какие автомобили сейчас есть в наличии в автосалоне LUXE AUTO 09?'
            )}
            target="_blank"
            rel="noopener noreferrer"
            className="w-full sm:w-auto inline-flex items-center justify-center gap-2.5 px-7 py-4 rounded-xl bg-[#25D366] hover:bg-[#20BD5A] text-zinc-950 font-bold text-base transition-all duration-200 shadow-lg"
          >
            <WhatsAppIcon className="w-5 h-5" />
            Узнать о наличии в WhatsApp
          </a>

          <a
            href={SITE_CONFIG.instagramUrl}
            target="_blank"
            rel="noopener noreferrer"
            className="w-full sm:w-auto inline-flex items-center justify-center gap-2.5 px-7 py-4 rounded-xl bg-zinc-800 hover:bg-zinc-700 text-white border border-zinc-600 hover:border-[#D4AF37] font-semibold text-base transition-all duration-200"
          >
            <InstagramIcon className="w-5 h-5 text-[#E5C158]" />
            Смотреть в Instagram {SITE_CONFIG.instagramHandle}
          </a>
        </div>
      </div>
    </div>
  );
};

// ============================================================================
// 6. КОМПОНЕНТ: КАРТОЧКА АВТОМОБИЛЯ (Без фото, строгий премиальный дизайн)
// ============================================================================
const CarCard = ({ car, onSelectCar }) => {
  return (
    <article className="rounded-2xl border border-zinc-700/80 bg-zinc-900 hover:border-[#D4AF37] overflow-hidden transition-all duration-200 flex flex-col justify-between shadow-xl">
      <div>
        <div
          onClick={() => onSelectCar(car)}
          className="p-6 bg-zinc-950 border-b border-zinc-800 cursor-pointer"
        >
          <div className="flex items-center justify-between gap-2 mb-4">
            <span className="px-3 py-1 rounded-lg bg-zinc-900 border border-zinc-700 text-xs font-semibold text-white">
              {car.year} г.
            </span>
            {car.bodyType && (
              <span className="px-3 py-1 rounded-lg bg-zinc-900 border border-zinc-700 text-xs text-zinc-200">
                {car.bodyType}
              </span>
            )}
          </div>

          <p className="text-[11px] uppercase tracking-[0.2em] text-zinc-400 mb-1">
            {SITE_CONFIG.name} • В наличии
          </p>
          <h3 className="text-xl sm:text-2xl font-bold text-white mb-3">
            {car.brand} {car.model}
          </h3>
          <p className="text-2xl sm:text-3xl font-bold text-[#E5C158]">
            {formatPrice(car.price)} <span className="text-lg font-semibold">₸</span>
          </p>
        </div>

        <div className="p-5">
          <div className="grid grid-cols-2 gap-2.5 text-xs text-zinc-200">
            <div className="flex items-center gap-2 bg-zinc-950 px-3 py-2 rounded-lg border border-zinc-800">
              <Gauge className="w-3.5 h-3.5 text-[#D4AF37] shrink-0" />
              <span className="truncate">{formatMileage(car.mileage)}</span>
            </div>
            <div className="flex items-center gap-2 bg-zinc-950 px-3 py-2 rounded-lg border border-zinc-800">
              <Fuel className="w-3.5 h-3.5 text-[#D4AF37] shrink-0" />
              <span className="truncate">{car.engine || 'Бензин'}</span>
            </div>
            <div className="flex items-center gap-2 bg-zinc-950 px-3 py-2 rounded-lg border border-zinc-800">
              <Settings2 className="w-3.5 h-3.5 text-[#D4AF37] shrink-0" />
              <span className="truncate">{car.transmission || 'Автомат'}</span>
            </div>
            <div className="flex items-center gap-2 bg-zinc-950 px-3 py-2 rounded-lg border border-zinc-800">
              <Calendar className="w-3.5 h-3.5 text-[#D4AF37] shrink-0" />
              <span className="truncate">{car.year} год</span>
            </div>
          </div>
        </div>
      </div>

      <div className="p-5 pt-0 flex flex-col sm:flex-row gap-2.5">
        <button
          onClick={() => onSelectCar(car)}
          className="flex-1 py-3 px-4 rounded-xl bg-zinc-800 hover:bg-zinc-700 text-white text-sm font-semibold border border-zinc-600 transition-colors text-center"
        >
          Подробнее
        </button>
        <a
          href={buildCarInquiryWhatsAppLink(car)}
          target="_blank"
          rel="noopener noreferrer"
          className="flex-1 py-3 px-4 rounded-xl bg-[#D4AF37] hover:bg-[#E5C158] text-zinc-950 text-sm font-bold transition-colors inline-flex items-center justify-center gap-2 text-center"
        >
          <WhatsAppIcon className="w-4 h-4 shrink-0" />
          Узнать о покупке
        </a>
      </div>
    </article>
  );
};

// ============================================================================
// 7. КОМПОНЕНТ: ДЕТАЛЬНАЯ СТРАНИЦА АВТОМОБИЛЯ
// ============================================================================
const CarDetailView = ({ car, onBack, onOpenLeadModal }) => {
  useEffect(() => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }, [car]);

  const specs = [
    { label: 'Марка и модель', value: `${car.brand} ${car.model}` },
    { label: 'Год выпуска', value: `${car.year} г.` },
    { label: 'Пробег', value: formatMileage(car.mileage) },
    { label: 'Двигатель', value: car.engine || 'Не указан' },
    { label: 'Коробка передач', value: car.transmission || 'Автомат' },
    { label: 'Тип кузова', value: car.bodyType || 'Седан' },
    { label: 'Привод', value: car.drive || 'Полный' },
    { label: 'Цвет', value: car.color || 'Чёрный' }
  ];

  return (
    <section className="pt-28 pb-20 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto">
      <div className="mb-6 flex items-center justify-between">
        <button
          onClick={onBack}
          className="inline-flex items-center gap-2 text-sm text-zinc-300 hover:text-[#E5C158] transition-colors py-2"
        >
          <ChevronLeft className="w-4 h-4" />
          Назад в каталог
        </button>
        <span className="text-xs text-zinc-400 hidden sm:inline">
          В наличии: {SITE_CONFIG.shortAddress}
        </span>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 lg:gap-10">
        <div className="lg:col-span-7 space-y-6">
          <div className="rounded-3xl border border-zinc-700 bg-zinc-900 p-8 sm:p-10">
            <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-[#D4AF37]/15 border border-[#D4AF37]/40 text-[#E5C158] text-xs font-bold uppercase tracking-widest mb-6">
              <ShieldCheck className="w-4 h-4" />
              Проверенный автомобиль • {SITE_CONFIG.name}
            </div>

            <h2 className="text-3xl sm:text-4xl font-bold text-white tracking-tight mb-3">
              {car.brand} {car.model}
            </h2>
            <p className="text-zinc-300 text-sm sm:text-base mb-8">
              Год выпуска: <span className="text-white font-semibold">{car.year}</span> • Пробег:{' '}
              <span className="text-white font-semibold">{formatMileage(car.mileage)}</span>
            </p>

            <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 pt-6 border-t border-zinc-800">
              <div className="p-3.5 rounded-xl bg-zinc-950 border border-zinc-800">
                <span className="block text-[11px] text-zinc-400 uppercase mb-1">Двигатель</span>
                <span className="text-sm font-semibold text-white">{car.engine || 'Не указан'}</span>
              </div>
              <div className="p-3.5 rounded-xl bg-zinc-950 border border-zinc-800">
                <span className="block text-[11px] text-zinc-400 uppercase mb-1">КПП</span>
                <span className="text-sm font-semibold text-white">{car.transmission || 'Автомат'}</span>
              </div>
              <div className="p-3.5 rounded-xl bg-zinc-950 border border-zinc-800">
                <span className="block text-[11px] text-zinc-400 uppercase mb-1">Привод</span>
                <span className="text-sm font-semibold text-white">{car.drive || 'Полный'}</span>
              </div>
              <div className="p-3.5 rounded-xl bg-zinc-950 border border-zinc-800">
                <span className="block text-[11px] text-zinc-400 uppercase mb-1">Кузов</span>
                <span className="text-sm font-semibold text-white">{car.bodyType || 'Седан'}</span>
              </div>
            </div>
          </div>

          <div className="rounded-2xl border border-zinc-700 bg-zinc-900 p-6 sm:p-8">
            <h2 className="text-lg font-bold text-white mb-3">Описание автомобиля</h2>
            <p className="text-zinc-200 leading-relaxed whitespace-pre-line text-sm sm:text-base">
              {car.description ||
                `Автомобиль ${car.brand} ${car.model} (${car.year} г.) прошёл комплексную техническую и юридическую проверку в автосалоне LUXE AUTO 09 (г. Караганда, ул. Таттимбета, 709). Доступно приобретение за наличный расчёт, в автокредит через банки-партнёры РК или по программе Trade-in.`}
            </p>
          </div>
        </div>

        <div className="lg:col-span-5 space-y-6">
          <div className="rounded-3xl border border-zinc-700 bg-zinc-900 p-6 sm:p-8 shadow-2xl">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-500/15 border border-emerald-500/40 text-emerald-300 text-xs font-semibold mb-4">
              <CheckCircle2 className="w-3.5 h-3.5" />
              Проверен и готов к продаже
            </div>

            <h1 className="text-2xl sm:text-3xl font-bold text-white tracking-tight mb-2">
              {car.brand} {car.model}, {car.year}
            </h1>

            <div className="text-3xl sm:text-4xl font-bold text-[#E5C158] mb-6">
              {formatPrice(car.price)} <span className="text-xl font-semibold">₸</span>
            </div>

            <div className="space-y-3 mb-8">
              <a
                href={buildCarInquiryWhatsAppLink(car)}
                target="_blank"
                rel="noopener noreferrer"
                className="w-full py-4 px-6 rounded-xl bg-[#25D366] hover:bg-[#20BD5A] text-zinc-950 font-bold text-base inline-flex items-center justify-center gap-2.5 transition-colors shadow-lg"
              >
                <WhatsAppIcon className="w-5 h-5" />
                Узнать подробнее в WhatsApp
              </a>

              <button
                onClick={() => onOpenLeadModal(`${car.brand} ${car.model} (${car.year} г.) — ${formatPrice(car.price)} ₸`)}
                className="w-full py-4 px-6 rounded-xl bg-[#D4AF37] hover:bg-[#E5C158] text-zinc-950 font-bold text-base transition-colors"
              >
                Оставить заявку
              </button>
            </div>

            <div className="border-t border-zinc-800 pt-6">
              <h3 className="text-xs font-bold uppercase tracking-widest text-zinc-400 mb-4">
                Характеристики
              </h3>
              <dl className="divide-y divide-zinc-800 text-sm">
                {specs.map((item) => (
                  <div key={item.label} className="py-2.5 flex items-center justify-between gap-4">
                    <dt className="text-zinc-400">{item.label}</dt>
                    <dd className="text-white font-semibold text-right">{item.value}</dd>
                  </div>
                ))}
              </dl>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};

// ============================================================================
// 8. МОДАЛЬНОЕ ОКНО: ОСТАВИТЬ ЗАЯВКУ (Передача в WhatsApp)
// ============================================================================
const LeadModal = ({ isOpen, onClose, initialSubject = '' }) => {
  const [name, setName] = useState('');
  const [phone, setPhone] = useState('');
  const [comment, setComment] = useState('');

  useEffect(() => {
    if (isOpen) {
      setComment(initialSubject ? `Интересует: ${initialSubject}` : '');
    }
  }, [isOpen, initialSubject]);

  if (!isOpen) return null;

  const handleSubmit = (e) => {
    e.preventDefault();
    const text = `Здравствуйте! Заявка с сайта LUXE AUTO 09.\nИмя: ${name || 'Не указано'}\nТелефон: ${phone || 'Не указан'}\n${comment ? `Комментарий: ${comment}` : ''}`;
    window.open(buildWhatsAppLink(text), '_blank', 'noopener,noreferrer');
    onClose();
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/85">
      <div className="relative w-full max-w-md rounded-3xl border border-zinc-700 bg-zinc-900 p-6 sm:p-8 shadow-2xl">
        <button
          onClick={onClose}
          aria-label="Закрыть"
          className="absolute top-5 right-5 w-9 h-9 rounded-full bg-zinc-800 hover:bg-zinc-700 text-zinc-200 flex items-center justify-center transition-colors"
        >
          <X className="w-4 h-4" />
        </button>

        <span className="text-xs font-bold uppercase tracking-widest text-[#E5C158] block mb-2">
          LUXE AUTO 09 • Караганда
        </span>
        <h3 className="text-2xl font-bold text-white mb-2">Оставить заявку</h3>
        <p className="text-sm text-zinc-300 mb-6">
          Укажите ваши контакты — мы сразу сформируем обращение в WhatsApp менеджера автосалона.
        </p>

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block text-xs font-semibold text-zinc-300 mb-1.5">Ваше имя</label>
            <input
              type="text"
              required
              value={name}
              onChange={(e) => setName(e.target.value)}
              placeholder="Например, Арман"
              className="w-full px-4 py-3 rounded-xl bg-zinc-950 border border-zinc-700 text-white placeholder-zinc-500 focus:outline-none focus:border-[#D4AF37] text-sm"
            />
          </div>
          <div>
            <label className="block text-xs font-semibold text-zinc-300 mb-1.5">Номер телефона</label>
            <input
              type="tel"
              required
              value={phone}
              onChange={(e) => setPhone(e.target.value)}
              placeholder="+7 (7__) ___-__-__"
              className="w-full px-4 py-3 rounded-xl bg-zinc-950 border border-zinc-700 text-white placeholder-zinc-500 focus:outline-none focus:border-[#D4AF37] text-sm"
            />
          </div>
          <div>
            <label className="block text-xs font-semibold text-zinc-300 mb-1.5">Комментарий или запрос</label>
            <textarea
              rows={3}
              value={comment}
              onChange={(e) => setComment(e.target.value)}
              placeholder="Покупка, Trade-in, автокредит или выкуп..."
              className="w-full px-4 py-3 rounded-xl bg-zinc-950 border border-zinc-700 text-white placeholder-zinc-500 focus:outline-none focus:border-[#D4AF37] text-sm"
            />
          </div>

          <button
            type="submit"
            className="w-full py-3.5 px-6 rounded-xl bg-[#D4AF37] hover:bg-[#E5C158] text-zinc-950 font-bold text-sm inline-flex items-center justify-center gap-2 transition-colors"
          >
            <WhatsAppIcon className="w-4 h-4" />
            Отправить заявку в WhatsApp
          </button>
        </form>
      </div>
    </div>
  );
};

// ============================================================================
// 9. ГЛАВНОЕ ПРИЛОЖЕНИЕ (App)
// ============================================================================
export default function App() {
  const [activePage, setActivePage] = useState('home');
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  const cars = INITIAL_CARS;

  const [selectedCar, setSelectedCar] = useState(null);
  const [leadModalOpen, setLeadModalOpen] = useState(false);
  const [leadSubject, setLeadSubject] = useState('');

  // Фильтры каталога
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedBrand, setSelectedBrand] = useState('');
  const [priceFrom, setPriceFrom] = useState('');
  const [priceTo, setPriceTo] = useState('');
  const [selectedYear, setSelectedYear] = useState('');
  const [selectedBodyType, setSelectedBodyType] = useState('');
  const [selectedTransmission, setSelectedTransmission] = useState('');
  const [sortBy, setSortBy] = useState('newest');
  const [mobileFiltersOpen, setMobileFiltersOpen] = useState(false);

  // SEO заголовок
  useEffect(() => {
    if (activePage === 'car-detail' && selectedCar) {
      document.title = `${selectedCar.brand} ${selectedCar.model} ${selectedCar.year} — Купить в Караганде | LUXE AUTO 09`;
    } else {
      document.title = 'LUXE AUTO 09 — Автомобильный салон в Караганде | Продажа, Trade-in, Автокредит';
    }
  }, [activePage, selectedCar]);

  const uniqueBrands = useMemo(
    () => Array.from(new Set(cars.map((c) => c.brand).filter(Boolean))).sort(),
    [cars]
  );
  const uniqueYears = useMemo(
    () => Array.from(new Set(cars.map((c) => c.year).filter(Boolean))).sort((a, b) => b - a),
    [cars]
  );
  const uniqueBodyTypes = useMemo(
    () => Array.from(new Set(cars.map((c) => c.bodyType).filter(Boolean))).sort(),
    [cars]
  );
  const uniqueTransmissions = useMemo(
    () => Array.from(new Set(cars.map((c) => c.transmission).filter(Boolean))).sort(),
    [cars]
  );

  const filteredCars = useMemo(() => {
    const q = searchQuery.trim().toLowerCase();
    const minP = priceFrom ? Number(priceFrom) : null;
    const maxP = priceTo ? Number(priceTo) : null;

    const result = cars.filter((car) => {
      if (q) {
        const fullName = `${car.brand} ${car.model} ${car.year}`.toLowerCase();
        if (!fullName.includes(q)) return false;
      }
      if (selectedBrand && car.brand !== selectedBrand) return false;
      if (minP !== null && !Number.isNaN(minP) && car.price < minP) return false;
      if (maxP !== null && !Number.isNaN(maxP) && car.price > maxP) return false;
      if (selectedYear && String(car.year) !== String(selectedYear)) return false;
      if (selectedBodyType && car.bodyType !== selectedBodyType) return false;
      if (selectedTransmission && car.transmission !== selectedTransmission) return false;
      return true;
    });

    return [...result].sort((a, b) => {
      if (sortBy === 'price-asc') return a.price - b.price;
      if (sortBy === 'price-desc') return b.price - a.price;
      if (sortBy === 'year-desc') return b.year - a.year;
      return 0;
    });
  }, [
    cars,
    searchQuery,
    selectedBrand,
    priceFrom,
    priceTo,
    selectedYear,
    selectedBodyType,
    selectedTransmission,
    sortBy
  ]);

  const resetFilters = () => {
    setSearchQuery('');
    setSelectedBrand('');
    setPriceFrom('');
    setPriceTo('');
    setSelectedYear('');
    setSelectedBodyType('');
    setSelectedTransmission('');
    setSortBy('newest');
  };

  const navigateTo = (page) => {
    setActivePage(page);
    setMobileMenuOpen(false);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const handleOpenCar = (car) => {
    setSelectedCar(car);
    setActivePage('car-detail');
  };

  const handleOpenLead = (subject = '') => {
    setLeadSubject(subject);
    setLeadModalOpen(true);
  };

  const navLinks = [
    { id: 'home', label: 'Главная' },
    { id: 'catalog', label: 'Каталог' },
    { id: 'about', label: 'О нас' },
    { id: 'services', label: 'Услуги' },
    { id: 'contacts', label: 'Контакты' }
  ];

  // ==========================================================================
  // СЕКЦИЯ КАТАЛОГА
  // ==========================================================================
  const renderCatalogSection = (isStandalonePage = false) => (
    <section
      id="catalog-section"
      className={`${isStandalonePage ? 'pt-28 pb-24' : 'py-20 sm:py-24'} px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto`}
    >
      <div className="flex flex-col md:flex-row md:items-end justify-between gap-6 mb-10">
        <div>
          <span className="text-xs font-bold uppercase tracking-[0.25em] text-[#E5C158] block mb-3">
            Автомобили в наличии
          </span>
          <h2 className="text-3xl sm:text-4xl md:text-5xl font-bold text-white tracking-tight">
            {isStandalonePage ? 'Каталог автомобилей' : 'Актуальные предложения'}
          </h2>
        </div>

        {!isStandalonePage && (
          <button
            onClick={() => navigateTo('catalog')}
            className="inline-flex items-center gap-2 text-sm font-bold text-[#E5C158] hover:text-white transition-colors"
          >
            Открыть полный каталог
            <ArrowUpRight className="w-4 h-4" />
          </button>
        )}
      </div>

      {/* Панель поиска и фильтров */}
      {(isStandalonePage || cars.length > 0) && (
        <div className="mb-8 rounded-2xl border border-zinc-700 bg-zinc-900 p-4 sm:p-6">
          <div className="flex flex-col sm:flex-row gap-3">
            <div className="relative flex-1">
              <Search className="w-4 h-4 text-zinc-400 absolute left-4 top-1/2 -translate-y-1/2" />
              <input
                type="text"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                placeholder="Поиск по марке или модели..."
                className="w-full pl-11 pr-4 py-3 rounded-xl bg-zinc-950 border border-zinc-700 text-sm text-white placeholder-zinc-400 focus:outline-none focus:border-[#D4AF37]"
              />
            </div>

            <button
              onClick={() => setMobileFiltersOpen(!mobileFiltersOpen)}
              className="lg:hidden inline-flex items-center justify-center gap-2 px-5 py-3 rounded-xl bg-zinc-800 border border-zinc-600 text-sm font-semibold text-white"
            >
              <SlidersHorizontal className="w-4 h-4 text-[#E5C158]" />
              Фильтры и сортировка
            </button>

            <div className="hidden lg:block w-56">
              <select
                value={sortBy}
                onChange={(e) => setSortBy(e.target.value)}
                className="w-full px-4 py-3 rounded-xl bg-zinc-950 border border-zinc-700 text-sm text-white focus:outline-none focus:border-[#D4AF37]"
              >
                <option value="newest">Сначала новые</option>
                <option value="price-asc">Цена: по возрастанию</option>
                <option value="price-desc">Цена: по убыванию</option>
                <option value="year-desc">Год: сначала свежие</option>
              </select>
            </div>
          </div>

          <div
            className={`${
              mobileFiltersOpen ? 'grid' : 'hidden'
            } lg:grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-6 gap-3 mt-4 pt-4 border-t border-zinc-800`}
          >
            <select
              value={selectedBrand}
              onChange={(e) => setSelectedBrand(e.target.value)}
              className="px-3.5 py-2.5 rounded-xl bg-zinc-950 border border-zinc-700 text-sm text-white focus:outline-none focus:border-[#D4AF37]"
            >
              <option value="">Все марки</option>
              {uniqueBrands.map((brand) => (
                <option key={brand} value={brand}>
                  {brand}
                </option>
              ))}
            </select>

            <input
              type="number"
              value={priceFrom}
              onChange={(e) => setPriceFrom(e.target.value)}
              placeholder="Цена от (₸)"
              className="px-3.5 py-2.5 rounded-xl bg-zinc-950 border border-zinc-700 text-sm text-white placeholder-zinc-400 focus:outline-none focus:border-[#D4AF37]"
            />

            <input
              type="number"
              value={priceTo}
              onChange={(e) => setPriceTo(e.target.value)}
              placeholder="Цена до (₸)"
              className="px-3.5 py-2.5 rounded-xl bg-zinc-950 border border-zinc-700 text-sm text-white placeholder-zinc-400 focus:outline-none focus:border-[#D4AF37]"
            />

            <select
              value={selectedYear}
              onChange={(e) => setSelectedYear(e.target.value)}
              className="px-3.5 py-2.5 rounded-xl bg-zinc-950 border border-zinc-700 text-sm text-white focus:outline-none focus:border-[#D4AF37]"
            >
              <option value="">Любой год</option>
              {uniqueYears.map((y) => (
                <option key={y} value={y}>
                  {y} г.
                </option>
              ))}
            </select>

            <select
              value={selectedBodyType}
              onChange={(e) => setSelectedBodyType(e.target.value)}
              className="px-3.5 py-2.5 rounded-xl bg-zinc-950 border border-zinc-700 text-sm text-white focus:outline-none focus:border-[#D4AF37]"
            >
              <option value="">Любой кузов</option>
              {uniqueBodyTypes.map((body) => (
                <option key={body} value={body}>
                  {body}
                </option>
              ))}
            </select>

            <select
              value={selectedTransmission}
              onChange={(e) => setSelectedTransmission(e.target.value)}
              className="px-3.5 py-2.5 rounded-xl bg-zinc-950 border border-zinc-700 text-sm text-white focus:outline-none focus:border-[#D4AF37]"
            >
              <option value="">Любая КПП</option>
              {uniqueTransmissions.map((tr) => (
                <option key={tr} value={tr}>
                  {tr}
                </option>
              ))}
            </select>

            <div className="lg:hidden">
              <select
                value={sortBy}
                onChange={(e) => setSortBy(e.target.value)}
                className="w-full px-3.5 py-2.5 rounded-xl bg-zinc-950 border border-zinc-700 text-sm text-white"
              >
                <option value="newest">Сначала новые</option>
                <option value="price-asc">Цена: по возрастанию</option>
                <option value="price-desc">Цена: по убыванию</option>
                <option value="year-desc">Год: сначала свежие</option>
              </select>
            </div>
          </div>
        </div>
      )}

      {cars.length === 0 ? (
        <EmptyCatalogState />
      ) : filteredCars.length === 0 ? (
        <EmptyCatalogState isFiltered onResetFilters={resetFilters} />
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 sm:gap-8">
          {(isStandalonePage ? filteredCars : filteredCars.slice(0, 6)).map((car) => (
            <CarCard key={car.id} car={car} onSelectCar={handleOpenCar} />
          ))}
        </div>
      )}
    </section>
  );

  // ==========================================================================
  // СЕКЦИЯ УСЛУГ (Продажа, Выкуп, Trade-in, Автокредит)
  // ==========================================================================
  const renderServicesSection = (isStandalonePage = false) => {
    const services = [
      {
        icon: Car,
        title: 'Продажа автомобилей',
        desc: 'Тщательно отобранные автомобили с пробегом и без пробега по РК. Полная предпродажная диагностика и гарантия юридической чистоты.',
        actionText: 'Подобрать автомобиль',
        waMessage: 'Здравствуйте! Интересует покупка автомобиля в автосалоне LUXE AUTO 09.'
      },
      {
        icon: RefreshCw,
        title: 'Trade-in (Обмен)',
        desc: 'Обменяйте ваш текущий автомобиль на любой понравившийся из нашего салона с доплатой в обе стороны по честной рыночной оценке.',
        actionText: 'Оценить авто для Trade-in',
        waMessage: 'Здравствуйте! Хотел бы узнать условия обмена по программе Trade-in в LUXE AUTO 09.'
      },
      {
        icon: CreditCard,
        title: 'Автокредит',
        desc: 'Оформление автокредита через ведущие банки Казахстана на выгодных условиях. Минимальный пакет документов и быстрое одобрение.',
        actionText: 'Рассчитать автокредит',
        waMessage: 'Здравствуйте! Подскажите условия оформления автокредита в LUXE AUTO 09.'
      },
      {
        icon: BadgeDollarSign,
        title: 'Срочный выкуп авто',
        desc: 'Выкупим ваш автомобиль в день обращения. Бесплатная оценка в шоуруме на ул. Таттимбета, 709 и мгновенная выплата.',
        actionText: 'Продать автомобиль',
        waMessage: 'Здравствуйте! Хочу предложить свой автомобиль на выкуп в LUXE AUTO 09.'
      }
    ];

    return (
      <section
        className={`${
          isStandalonePage ? 'pt-28 pb-24' : 'py-20 sm:py-24 border-t border-zinc-800'
        } px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto`}
      >
        <div className="max-w-3xl mb-14">
          <span className="text-xs font-bold uppercase tracking-[0.25em] text-[#E5C158] block mb-3">
            Сервис премиального уровня
          </span>
          <h2 className="text-3xl sm:text-4xl md:text-5xl font-bold text-white tracking-tight mb-4">
            Услуги автосалона LUXE AUTO 09
          </h2>
          <p className="text-zinc-300 text-base sm:text-lg">
            Полный комплекс финансовых и дилерских услуг в одном месте — прозрачно, быстро и безопасно.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 sm:gap-8">
          {services.map((srv) => {
            const IconComponent = srv.icon;
            return (
              <div
                key={srv.title}
                className="rounded-3xl border border-zinc-700 bg-zinc-900 hover:border-[#D4AF37] p-7 sm:p-9 transition-all duration-200 flex flex-col justify-between shadow-xl"
              >
                <div>
                  <div className="w-14 h-14 rounded-2xl bg-[#D4AF37]/15 border border-[#D4AF37]/40 flex items-center justify-center text-[#E5C158] mb-6">
                    <IconComponent className="w-7 h-7" />
                  </div>
                  <h3 className="text-2xl font-bold text-white mb-3">{srv.title}</h3>
                  <p className="text-zinc-300 leading-relaxed mb-8">{srv.desc}</p>
                </div>

                <div className="flex flex-wrap items-center gap-4 pt-4 border-t border-zinc-800">
                  <a
                    href={buildWhatsAppLink(srv.waMessage)}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="inline-flex items-center gap-2 text-sm font-bold text-[#E5C158] hover:text-white transition-colors"
                  >
                    <WhatsAppIcon className="w-4 h-4" />
                    {srv.actionText}
                    <ArrowUpRight className="w-4 h-4" />
                  </a>
                </div>
              </div>
            );
          })}
        </div>

        {/* Баннер Trade-in (Без фото) */}
        <div className="mt-12 rounded-3xl border border-[#D4AF37]/40 bg-zinc-900 p-8 sm:p-12 shadow-2xl">
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
            <div className="lg:col-span-8">
              <span className="text-xs font-bold uppercase tracking-[0.2em] text-[#E5C158] block mb-3">
                Trade-in & Автокредит
              </span>
              <h3 className="text-2xl sm:text-3xl font-bold text-white mb-4">
                Обменяйте ваш автомобиль на новый за один визит
              </h3>
              <p className="text-zinc-300 text-sm sm:text-base leading-relaxed mb-7 max-w-2xl">
                Приезжайте в наш шоурум на улице Таттимбета, 709. Проведём бесплатную оценку вашего автомобиля, зачтём его стоимость в качестве первоначального взноса и оформим кредит на оставшуюся сумму.
              </p>
              <div className="flex flex-wrap gap-3">
                <a
                  href={buildWhatsAppLink('Здравствуйте! Хочу рассчитать Trade-in или автокредит в LUXE AUTO 09.')}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="inline-flex items-center gap-2.5 px-6 py-3.5 rounded-xl bg-[#D4AF37] hover:bg-[#E5C158] text-zinc-950 font-bold text-sm transition-colors"
                >
                  <WhatsAppIcon className="w-4 h-4" />
                  Оценить авто в WhatsApp
                </a>
                <button
                  onClick={() => handleOpenLead('Расчёт Trade-in / Автокредита')}
                  className="inline-flex items-center gap-2 px-6 py-3.5 rounded-xl bg-zinc-800 hover:bg-zinc-700 text-white font-semibold text-sm border border-zinc-600 transition-colors"
                >
                  Оставить заявку на расчёт
                </button>
              </div>
            </div>

            <div className="lg:col-span-4 grid grid-cols-1 gap-3.5">
              <div className="p-4 rounded-2xl bg-zinc-950 border border-zinc-800">
                <p className="text-xs uppercase tracking-wider text-zinc-400 mb-1">Шаг 01</p>
                <p className="text-sm font-semibold text-white">Бесплатная оценка за 30 минут</p>
              </div>
              <div className="p-4 rounded-2xl bg-zinc-950 border border-zinc-800">
                <p className="text-xs uppercase tracking-wider text-zinc-400 mb-1">Шаг 02</p>
                <p className="text-sm font-semibold text-white">Зачёт авто в первоначальный взнос</p>
              </div>
              <div className="p-4 rounded-2xl bg-zinc-950 border border-zinc-800">
                <p className="text-xs uppercase tracking-wider text-zinc-400 mb-1">Шаг 03</p>
                <p className="text-sm font-semibold text-[#E5C158]">Выезд на новом авто в тот же день</p>
              </div>
            </div>
          </div>
        </div>
      </section>
    );
  };

  // ==========================================================================
  // СЕКЦИЯ О НАС (Без фото)
  // ==========================================================================
  const renderAboutSection = (isStandalonePage = false) => (
    <section
      className={`${
        isStandalonePage ? 'pt-28 pb-24' : 'py-20 sm:py-24 border-t border-zinc-800'
      } px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto`}
    >
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-10 lg:gap-14 items-center">
        <div className="lg:col-span-5">
          <div className="rounded-3xl border border-zinc-700 bg-zinc-900 p-8 sm:p-10 shadow-2xl">
            <div className="space-y-6">
              <div className="w-14 h-14 rounded-2xl bg-[#D4AF37] flex items-center justify-center text-zinc-950 font-black text-xl tracking-tighter">
                09
              </div>

              <div>
                <p className="text-xs uppercase tracking-[0.25em] text-[#E5C158] font-bold mb-2">
                  Официальный шоурум
                </p>
                <h3 className="text-2xl sm:text-3xl font-extrabold text-white tracking-wide">
                  {SITE_CONFIG.name}
                </h3>
              </div>

              <div className="h-px bg-zinc-800" />

              <blockquote className="text-lg sm:text-xl font-medium text-zinc-100 italic leading-relaxed">
                «{SITE_CONFIG.tagline}»
              </blockquote>

              <div className="pt-2 space-y-2.5 text-sm text-zinc-300">
                <p className="flex items-center gap-2.5">
                  <MapPin className="w-4 h-4 text-[#E5C158] shrink-0" />
                  <span>{SITE_CONFIG.address}</span>
                </p>
                <p className="flex items-center gap-2.5">
                  <Clock className="w-4 h-4 text-[#E5C158] shrink-0" />
                  <span>{SITE_CONFIG.workingHours}</span>
                </p>
              </div>
            </div>
          </div>
        </div>

        <div className="lg:col-span-7 space-y-6">
          <span className="text-xs font-bold uppercase tracking-[0.25em] text-[#E5C158] block">
            О компании
          </span>
          <h2 className="text-3xl sm:text-4xl md:text-5xl font-bold text-white tracking-tight leading-tight">
            Новый стандарт покупки автомобилей в Караганде
          </h2>
          <p className="text-zinc-200 text-base sm:text-lg leading-relaxed">
            <strong className="text-white">LUXE AUTO 09</strong> — современный автомобильный салон в Караганде, созданный для тех, кто ценит честность, комфорт и безупречное состояние каждого автомобиля.
          </p>
          <p className="text-zinc-300 text-sm sm:text-base leading-relaxed">
            Мы тщательно отбираем автомобили перед поступлением на площадку: проверяем юридическую чистоту по базам РК, историю владения и техническое состояние ключевых узлов. Вы получаете полную и достоверную информацию о каждом автомобиле ещё до приезда в шоурум.
          </p>

          <div className="grid grid-cols-2 sm:grid-cols-3 gap-4 pt-4">
            <div className="p-4 rounded-2xl bg-zinc-900 border border-zinc-700">
              <div className="text-2xl font-bold text-[#E5C158] mb-1">100%</div>
              <div className="text-xs text-zinc-300">Юридическая чистота сделок</div>
            </div>
            <div className="p-4 rounded-2xl bg-zinc-900 border border-zinc-700">
              <div className="text-2xl font-bold text-[#E5C158] mb-1">1 день</div>
              <div className="text-xs text-zinc-300">Оформление кредита и Trade-in</div>
            </div>
            <div className="p-4 rounded-2xl bg-zinc-900 border border-zinc-700 col-span-2 sm:col-span-1">
              <div className="text-2xl font-bold text-[#E5C158] mb-1">09:00–20:00</div>
              <div className="text-xs text-zinc-300">Работаем без выходных</div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );

  // ==========================================================================
  // СЕКЦИЯ КОНТАКТОВ
  // ==========================================================================
  const renderContactsSection = (isStandalonePage = false) => (
    <section
      id="contacts-section"
      className={`${
        isStandalonePage ? 'pt-28 pb-24' : 'py-20 sm:py-24 border-t border-zinc-800'
      } px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto`}
    >
      <div className="max-w-3xl mb-12">
        <span className="text-xs font-bold uppercase tracking-[0.25em] text-[#E5C158] block mb-3">
          Контакты и локация
        </span>
        <h2 className="text-3xl sm:text-4xl md:text-5xl font-bold text-white tracking-tight mb-4">
          Ждём вас в шоуруме LUXE AUTO 09
        </h2>
        <p className="text-zinc-300 text-base sm:text-lg">
          Приезжайте на осмотр автомобилей или свяжитесь с нами в WhatsApp для консультации.
        </p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-stretch">
        <div className="lg:col-span-5 rounded-3xl border border-zinc-700 bg-zinc-900 p-7 sm:p-9 flex flex-col justify-between space-y-8 shadow-xl">
          <div className="space-y-6">
            <div className="flex items-start gap-4">
              <div className="w-11 h-11 rounded-xl bg-[#D4AF37]/15 border border-[#D4AF37]/40 flex items-center justify-center text-[#E5C158] shrink-0">
                <MapPin className="w-5 h-5" />
              </div>
              <div>
                <h3 className="text-xs font-bold uppercase tracking-wider text-zinc-400 mb-1">
                  Адрес автосалона
                </h3>
                <p className="text-white font-semibold text-base leading-snug">
                  {SITE_CONFIG.address}
                </p>
              </div>
            </div>

            <div className="flex items-start gap-4">
              <div className="w-11 h-11 rounded-xl bg-[#D4AF37]/15 border border-[#D4AF37]/40 flex items-center justify-center text-[#E5C158] shrink-0">
                <Clock className="w-5 h-5" />
              </div>
              <div>
                <h3 className="text-xs font-bold uppercase tracking-wider text-zinc-400 mb-1">
                  График работы
                </h3>
                <p className="text-white font-semibold text-base">{SITE_CONFIG.workingHours}</p>
              </div>
            </div>

            <div className="flex items-start gap-4">
              <div className="w-11 h-11 rounded-xl bg-[#25D366]/15 border border-[#25D366]/40 flex items-center justify-center text-[#25D366] shrink-0">
                <Phone className="w-5 h-5" />
              </div>
              <div>
                <h3 className="text-xs font-bold uppercase tracking-wider text-zinc-400 mb-1">
                  Телефон и WhatsApp
                </h3>
                <a
                  href={SITE_CONFIG.whatsappBaseUrl}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="text-xl font-bold text-white hover:text-[#E5C158] transition-colors inline-block"
                >
                  {SITE_CONFIG.whatsappPhoneDisplay}
                </a>
              </div>
            </div>
          </div>

          <div className="space-y-3 pt-4 border-t border-zinc-800">
            <a
              href={buildWhatsAppLink('Здравствуйте! Хочу проконсультироваться по автомобилям в LUXE AUTO 09.')}
              target="_blank"
              rel="noopener noreferrer"
              className="w-full py-4 px-6 rounded-xl bg-[#25D366] hover:bg-[#20BD5A] text-zinc-950 font-bold text-base inline-flex items-center justify-center gap-2.5 transition-colors shadow-lg"
            >
              <WhatsAppIcon className="w-5 h-5" />
              Написать в WhatsApp
            </a>

            <a
              href={SITE_CONFIG.instagramUrl}
              target="_blank"
              rel="noopener noreferrer"
              className="w-full py-3.5 px-6 rounded-xl bg-zinc-800 hover:bg-zinc-700 text-white font-semibold text-sm border border-zinc-600 inline-flex items-center justify-center gap-2.5 transition-colors"
            >
              <InstagramIcon className="w-5 h-5 text-[#E5C158]" />
              Instagram {SITE_CONFIG.instagramHandle}
            </a>
          </div>
        </div>

        <div className="lg:col-span-7 rounded-3xl border border-zinc-700 bg-zinc-900 overflow-hidden flex flex-col min-h-[380px] shadow-xl">
          <div className="px-6 py-4 bg-zinc-950 border-b border-zinc-800 flex items-center justify-between gap-4">
            <div className="flex items-center gap-2 text-sm text-zinc-200 font-medium">
              <MapPin className="w-4 h-4 text-[#E5C158]" />
              <span>{SITE_CONFIG.shortAddress}</span>
            </div>
            <a
              href={SITE_CONFIG.googleMapsDirectUrl}
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center gap-1.5 text-xs font-bold text-[#E5C158] hover:text-white transition-colors"
            >
              Открыть на карте
              <ExternalLink className="w-3.5 h-3.5" />
            </a>
          </div>

          <div className="relative flex-1 w-full min-h-[340px]">
            <iframe
              title="Карта расположения автосалона LUXE AUTO 09 — Караганда, ул. Таттимбета, 709"
              src={SITE_CONFIG.mapEmbedUrl}
              className="w-full h-full min-h-[340px] border-0"
              loading="lazy"
            />
          </div>
        </div>
      </div>
    </section>
  );

  // ==========================================================================
  // ОСНОВНОЙ РЕНДЕР СТРАНИЦЫ
  // ==========================================================================
  return (
    <div
      style={{ backgroundColor: '#0B0B0E', color: '#FFFFFF' }}
      className="min-h-screen bg-[#0B0B0E] text-white font-sans antialiased flex flex-col justify-between"
    >
      {/* ШАПКА САЙТА */}
      <header className="fixed top-0 inset-x-0 z-40 bg-[#0B0B0E]/95 border-b border-zinc-800">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-20 flex items-center justify-between gap-4">
          <button
            onClick={() => navigateTo('home')}
            className="flex items-center gap-3 text-left"
          >
            <div className="w-10 h-10 rounded-xl bg-[#D4AF37] flex items-center justify-center text-zinc-950 font-black text-base tracking-tighter">
              09
            </div>
            <div>
              <span className="block text-lg sm:text-xl font-extrabold tracking-wider text-white leading-none">
                LUXE AUTO <span className="text-[#E5C158]">09</span>
              </span>
              <span className="block text-[10px] uppercase tracking-[0.22em] text-zinc-400 mt-1">
                Караганда • Автосалон
              </span>
            </div>
          </button>

          <nav className="hidden lg:flex items-center gap-8">
            {navLinks.map((link) => {
              const isActive =
                activePage === link.id || (link.id === 'catalog' && activePage === 'car-detail');
              return (
                <button
                  key={link.id}
                  onClick={() => navigateTo(link.id)}
                  className={`text-sm font-semibold transition-colors py-2 relative ${
                    isActive ? 'text-[#E5C158]' : 'text-zinc-200 hover:text-white'
                  }`}
                >
                  {link.label}
                  {isActive && (
                    <span className="absolute bottom-0 inset-x-0 h-0.5 bg-[#E5C158] rounded-full" />
                  )}
                </button>
              );
            })}
          </nav>

          <div className="hidden md:flex items-center gap-3">
            <a
              href={SITE_CONFIG.whatsappBaseUrl}
              target="_blank"
              rel="noopener noreferrer"
              className="text-sm font-semibold text-zinc-200 hover:text-[#E5C158] transition-colors mr-2"
            >
              {SITE_CONFIG.whatsappPhoneDisplay}
            </a>
            <a
              href={buildWhatsAppLink('Здравствуйте! Хочу получить консультацию по автомобилям LUXE AUTO 09.')}
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-[#D4AF37] hover:bg-[#E5C158] text-zinc-950 font-bold text-sm transition-colors"
            >
              <WhatsAppIcon className="w-4 h-4" />
              WhatsApp
            </a>
          </div>

          <button
            onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
            aria-label="Меню"
            className="lg:hidden w-11 h-11 rounded-xl bg-zinc-900 border border-zinc-700 text-white flex items-center justify-center"
          >
            {mobileMenuOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
          </button>
        </div>

        {mobileMenuOpen && (
          <div className="lg:hidden bg-[#0B0B0E] border-b border-zinc-800 px-4 pt-3 pb-6 space-y-2">
            {navLinks.map((link) => (
              <button
                key={link.id}
                onClick={() => navigateTo(link.id)}
                className={`block w-full text-left px-4 py-3.5 rounded-xl text-base font-semibold transition-colors ${
                  activePage === link.id
                    ? 'bg-[#D4AF37]/15 text-[#E5C158] border border-[#D4AF37]/40'
                    : 'text-zinc-200 hover:bg-zinc-900 hover:text-white'
                }`}
              >
                {link.label}
              </button>
            ))}

            <div className="pt-3 border-t border-zinc-800 flex flex-col gap-2.5">
              <a
                href={buildWhatsAppLink('Здравствуйте! Хочу узнать о наличии автомобилей в LUXE AUTO 09.')}
                target="_blank"
                rel="noopener noreferrer"
                className="w-full py-3.5 px-4 rounded-xl bg-[#25D366] text-zinc-950 font-bold text-sm inline-flex items-center justify-center gap-2"
              >
                <WhatsAppIcon className="w-4 h-4" />
                Написать в WhatsApp ({SITE_CONFIG.whatsappPhoneDisplay})
              </a>
              <a
                href={SITE_CONFIG.instagramUrl}
                target="_blank"
                rel="noopener noreferrer"
                className="w-full py-3 px-4 rounded-xl bg-zinc-900 border border-zinc-700 text-white font-semibold text-sm inline-flex items-center justify-center gap-2"
              >
                <InstagramIcon className="w-4 h-4 text-[#E5C158]" />
                Instagram {SITE_CONFIG.instagramHandle}
              </a>
            </div>
          </div>
        )}
      </header>

      {/* ОСНОВНОЙ КОНТЕНТ */}
      <main className="flex-1">
        {activePage === 'car-detail' && selectedCar ? (
          <CarDetailView
            car={selectedCar}
            onBack={() => navigateTo('catalog')}
            onOpenLeadModal={handleOpenLead}
          />
        ) : activePage === 'catalog' ? (
          renderCatalogSection(true)
        ) : activePage === 'about' ? (
          renderAboutSection(true)
        ) : activePage === 'services' ? (
          renderServicesSection(true)
        ) : activePage === 'contacts' ? (
          renderContactsSection(true)
        ) : (
          <>
            {/* ПЕРВЫЙ ЭКРАН (HERO) — Без фотографий, максимально контрастный и чёткий */}
            <section className="pt-32 pb-20 sm:pt-40 sm:pb-28 px-4 sm:px-6 lg:px-8 bg-[#0B0B0E] border-b border-zinc-800">
              <div className="max-w-7xl mx-auto">
                <div className="max-w-4xl">
                  <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-zinc-900 border border-[#D4AF37]/50 text-[#E5C158] text-xs font-bold uppercase tracking-[0.2em] mb-7">
                    <MapPin className="w-3.5 h-3.5" />
                    Караганда • ул. Таттимбета, 709
                  </div>

                  <h1 className="text-4xl sm:text-5xl md:text-6xl lg:text-7xl font-extrabold text-white tracking-tight leading-[1.1] mb-6">
                    Автомобили, которые выбирают{' '}
                    <span className="text-[#E5C158]">с уверенностью</span>
                  </h1>

                  <p className="text-zinc-200 text-base sm:text-xl leading-relaxed max-w-2xl mb-10">
                    Продажа, выкуп, Trade-in и автокредитование проверенных автомобилей в Караганде. Честная история, техническая диагностика и сопровождение сделки под ключ.
                  </p>

                  <div className="flex flex-col sm:flex-row items-stretch sm:items-center gap-4">
                    <button
                      onClick={() => navigateTo('catalog')}
                      className="px-8 py-4 rounded-xl bg-[#D4AF37] hover:bg-[#E5C158] text-zinc-950 font-bold text-base transition-colors inline-flex items-center justify-center gap-2.5 shadow-lg"
                    >
                      Смотреть каталог
                      <ArrowUpRight className="w-5 h-5" />
                    </button>

                    <a
                      href={buildWhatsAppLink(
                        'Здравствуйте! Хочу узнать о наличии автомобилей в автосалоне LUXE AUTO 09.'
                      )}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="px-8 py-4 rounded-xl bg-zinc-900 hover:bg-zinc-800 text-white font-semibold text-base border border-zinc-600 hover:border-[#D4AF37] transition-colors inline-flex items-center justify-center gap-2.5"
                    >
                      <WhatsAppIcon className="w-5 h-5 text-[#25D366]" />
                      Связаться в WhatsApp
                    </a>
                  </div>

                  <div className="mt-14 pt-8 border-t border-zinc-800 grid grid-cols-2 sm:grid-cols-4 gap-6">
                    <div>
                      <div className="text-xs text-zinc-400 uppercase tracking-wider mb-1">Локация</div>
                      <div className="text-sm sm:text-base font-bold text-white">г. Караганда</div>
                    </div>
                    <div>
                      <div className="text-xs text-zinc-400 uppercase tracking-wider mb-1">Адрес шоурума</div>
                      <div className="text-sm sm:text-base font-bold text-white">ул. Таттимбета, 709</div>
                    </div>
                    <div>
                      <div className="text-xs text-zinc-400 uppercase tracking-wider mb-1">График работы</div>
                      <div className="text-sm sm:text-base font-bold text-white">09:00 — 20:00</div>
                    </div>
                    <div>
                      <div className="text-xs text-zinc-400 uppercase tracking-wider mb-1">Финансирование</div>
                      <div className="text-sm sm:text-base font-bold text-[#E5C158]">Trade-in и Кредит</div>
                    </div>
                  </div>
                </div>
              </div>
            </section>

            {/* ПРЕИМУЩЕСТВА АВТОСАЛОНА */}
            <section className="py-16 sm:py-20 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto border-b border-zinc-800">
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
                {[
                  {
                    icon: ShieldCheck,
                    title: 'Юридическая гарантия',
                    desc: 'Каждый автомобиль проверяется на отсутствие залогов, арестов и ограничений.'
                  },
                  {
                    icon: FileCheck2,
                    title: 'Технический контроль',
                    desc: 'Диагностика двигателя, трансмиссии, ходовой части и лакокрасочного покрытия.'
                  },
                  {
                    icon: Award,
                    title: 'Прозрачная сделка',
                    desc: 'Честная цена без скрытых комиссий и навязанных дополнительных услуг.'
                  },
                  {
                    icon: Clock,
                    title: 'Оформление за 1 час',
                    desc: 'Быстрая регистрация, оформление автокредита и программы Trade-in на месте.'
                  }
                ].map((item) => {
                  const IconComp = item.icon;
                  return (
                    <div
                      key={item.title}
                      className="rounded-2xl border border-zinc-700 bg-zinc-900 p-6 transition-colors hover:border-[#D4AF37]"
                    >
                      <div className="w-11 h-11 rounded-xl bg-[#D4AF37]/15 border border-[#D4AF37]/40 flex items-center justify-center text-[#E5C158] mb-4">
                        <IconComp className="w-5 h-5" />
                      </div>
                      <h3 className="text-lg font-bold text-white mb-2">{item.title}</h3>
                      <p className="text-sm text-zinc-300 leading-relaxed">{item.desc}</p>
                    </div>
                  );
                })}
              </div>
            </section>

            {/* КАТАЛОГ */}
            {renderCatalogSection(false)}

            {/* УСЛУГИ И TRADE-IN */}
            {renderServicesSection(false)}

            {/* О НАС */}
            {renderAboutSection(false)}

            {/* КОНТАКТЫ И КАРТА */}
            {renderContactsSection(false)}
          </>
        )}
      </main>

      {/* ПОДВАЛ САЙТА */}
      <footer className="bg-zinc-950 border-t border-zinc-800 pt-14 pb-24 sm:pb-14 px-4 sm:px-6 lg:px-8">
        <div className="max-w-7xl mx-auto">
          <div className="grid grid-cols-1 md:grid-cols-12 gap-10 pb-12 border-b border-zinc-800">
            <div className="md:col-span-5 space-y-4">
              <div className="flex items-center gap-3">
                <div className="w-9 h-9 rounded-xl bg-[#D4AF37] flex items-center justify-center text-zinc-950 font-black text-sm">
                  09
                </div>
                <span className="text-xl font-extrabold tracking-wider text-white">
                  LUXE AUTO <span className="text-[#E5C158]">09</span>
                </span>
              </div>
              <p className="text-zinc-300 text-sm max-w-sm leading-relaxed">
                «{SITE_CONFIG.tagline}». Премиальный автомобильный салон в Караганде: продажа, выкуп, Trade-in и автокредитование.
              </p>
              <div className="flex items-center gap-3 pt-2">
                <a
                  href={SITE_CONFIG.whatsappBaseUrl}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl bg-zinc-900 hover:bg-zinc-800 border border-zinc-700 text-xs font-semibold text-white transition-colors"
                >
                  <WhatsAppIcon className="w-4 h-4 text-[#25D366]" />
                  WhatsApp
                </a>
                <a
                  href={SITE_CONFIG.instagramUrl}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl bg-zinc-900 hover:bg-zinc-800 border border-zinc-700 text-xs font-semibold text-white transition-colors"
                >
                  <InstagramIcon className="w-4 h-4 text-[#E5C158]" />
                  {SITE_CONFIG.instagramHandle}
                </a>
              </div>
            </div>

            <div className="md:col-span-3 space-y-3">
              <h4 className="text-xs font-bold uppercase tracking-widest text-zinc-400">Навигация</h4>
              <ul className="space-y-2.5 text-sm">
                {navLinks.map((link) => (
                  <li key={link.id}>
                    <button
                      onClick={() => navigateTo(link.id)}
                      className="text-zinc-300 hover:text-[#E5C158] transition-colors"
                    >
                      {link.label}
                    </button>
                  </li>
                ))}
              </ul>
            </div>

            <div className="md:col-span-4 space-y-3">
              <h4 className="text-xs font-bold uppercase tracking-widest text-zinc-400">Контакты</h4>
              <p className="text-sm text-zinc-300">{SITE_CONFIG.address}</p>
              <p className="text-sm text-zinc-300">{SITE_CONFIG.workingHours}</p>
              <a
                href={SITE_CONFIG.whatsappBaseUrl}
                target="_blank"
                rel="noopener noreferrer"
                className="inline-block text-base font-bold text-[#E5C158] hover:text-white transition-colors pt-1"
              >
                {SITE_CONFIG.whatsappPhoneDisplay}
              </a>
            </div>
          </div>

          <div className="pt-8 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-zinc-400">
            <p>© {new Date().getFullYear()} LUXE AUTO 09. Все права защищены. г. Караганда.</p>
            <p>{SITE_CONFIG.shortAddress}</p>
          </div>
        </div>
      </footer>

      {/* ПОСТОЯННАЯ ПЛАВАЮЩАЯ КНОПКА WHATSAPP */}
      <a
        href={buildWhatsAppLink('Здравствуйте! Пишу вам с сайта автосалона LUXE AUTO 09.')}
        target="_blank"
        rel="noopener noreferrer"
        aria-label="Написать в WhatsApp"
        className="fixed bottom-5 right-5 z-40 inline-flex items-center gap-2.5 px-5 py-3.5 rounded-full bg-[#25D366] hover:bg-[#20BD5A] text-zinc-950 font-bold text-sm shadow-2xl transition-transform hover:scale-105"
      >
        <WhatsAppIcon className="w-5 h-5" />
        <span className="hidden sm:inline">Написать в WhatsApp</span>
      </a>

      {/* МОДАЛЬНОЕ ОКНО ЗАЯВКИ */}
      <LeadModal
        isOpen={leadModalOpen}
        onClose={() => setLeadModalOpen(false)}
        initialSubject={leadSubject}
      />
    </div>
  );
}
