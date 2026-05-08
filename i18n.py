"""i18n.py — все тексты встроены, никаких внешних файлов."""

TEXTS = {
    "ru": {
        "location_request": (
            "Нажми кнопку ниже, чтобы продолжить.\n"
            "Это нужно для определения валюты и языка."
        ),
        "welcome": (
            "⭐ <b>Stars & Premium</b>\n\n"
            "Официальные товары Telegram по лучшим ценам.\n"
            "Быстро · Безопасно · Для всего мира."
        ),
        "choose_product": (
            "⭐ <b>Stars & Premium</b>\n\n"
            "Выбери, что хочешь купить:"
        ),
        "stars_title": "⭐ <b>Telegram Stars</b>",
        "stars_desc": "Используются для донатов, реакций и покупок внутри Telegram.",
        "stars_popular": "Популярные пакеты:",
        "stars_all_title": "⭐ <b>Все пакеты Stars</b>",
        "stars_all_desc": "Источник — Fragment, официальная платформа Telegram.\n🔥 Самые популярные пакеты.",
        "premium_title": "💎 <b>Telegram Premium</b>",
        "premium_desc": "Без рекламы · Эксклюзивные стикеры · Увеличенные лимиты · Приоритетная поддержка.",
        "choose_pack": "Выбери пакет:",
        "product_stars": "⭐ <b>{amount} Stars</b>",
        "product_premium": "💎 <b>Premium · {amount} мес.</b>",
        "product_price": "Цена: <b>{price}</b>",
        "choose_payment": "Выбери способ оплаты:",
        "creating_invoice": "Создаю счёт…",
        "invoice_sent": (
            "📩 Счёт отправлен выше.\n\n"
            "Оплати картой прямо в Telegram — данные защищены."
        ),
        "invoice_error": "Не удалось создать счёт. Попробуй ещё раз.",
        "not_paid": "Оплата пока не поступила. Подожди немного и проверь снова.",
        "already_paid": "Этот заказ уже оплачен.",
        "payment_confirmed": (
            "✅ <b>Оплата получена</b>\n\n"
            "<b>{label}</b>\n"
            "Заказ: <code>#{order_id}</code>\n\n"
            "Товар будет выдан в течение 15 минут."
        ),
        "delivery_msg": (
            "✅ <b>Оплата подтверждена</b>\n\n"
            "<b>{label}</b>\n"
            "Заказ: <code>#{order_id}</code>\n\n"
            "⏳ Выдача в течение 15 минут.\n"
            "Вопросы — напиши в поддержку."
        ),
        "orders_empty": (
            "📋 <b>Заказы</b>\n\n"
            "У тебя пока нет заказов.\n"
            "Купи Stars или Premium прямо сейчас!"
        ),
        "orders_title": "📋 <b>Твои заказы</b>",
        "support_text": (
            "💬 <b>Поддержка</b>\n\n"
            "Напиши нам — ответим в течение 15 минут."
        ),
        "order_done": (
            "✅ <b>Готово!</b>\n\n"
            "<b>{label}</b>\n"
            "Заказ: <code>#{order_id}</code>\n\n"
            "Спасибо за покупку!"
        ),
        # Кнопки
        "btn_location":    "Продолжить →",
        "btn_stars":       "⭐  Telegram Stars",
        "btn_premium":     "💎  Telegram Premium",
        "btn_orders":      "📋  Мои заказы",
        "btn_support":     "💬  Поддержка",
        "btn_show_all":    "Показать все пакеты →",
        "btn_payment":     "Выбрать способ оплаты →",
        "btn_pay_link":    "Перейти к оплате →",
        "btn_paid":        "✅  Я оплатил",
        "btn_cancel":      "Отмена",
        "btn_back":        "← Назад",
        "btn_main":        "← Главное меню",
        "btn_buy_more":    "Купить ещё →",
        "btn_support_link":"Написать в поддержку →",
    },

    "en": {
        "location_request": (
            "Press the button below to continue.\n"
            "This helps us detect your currency and language."
        ),
        "welcome": (
            "⭐ <b>Stars & Premium</b>\n\n"
            "Official Telegram products at the best prices.\n"
            "Fast · Secure · Worldwide."
        ),
        "choose_product": (
            "⭐ <b>Stars & Premium</b>\n\n"
            "Choose what you want to buy:"
        ),
        "stars_title": "⭐ <b>Telegram Stars</b>",
        "stars_desc": "Used for tipping, reactions and in-app purchases on Telegram.",
        "stars_popular": "Popular packs:",
        "stars_all_title": "⭐ <b>All Stars Packs</b>",
        "stars_all_desc": "Sourced from Fragment — Telegram's official platform.\n🔥 Most popular packs.",
        "premium_title": "💎 <b>Telegram Premium</b>",
        "premium_desc": "No ads · Exclusive stickers · Higher limits · Priority support.",
        "choose_pack": "Choose a pack:",
        "product_stars": "⭐ <b>{amount} Stars</b>",
        "product_premium": "💎 <b>Premium · {amount} months</b>",
        "product_price": "Price: <b>{price}</b>",
        "choose_payment": "Choose payment method:",
        "creating_invoice": "Creating invoice…",
        "invoice_sent": (
            "📩 Invoice sent above.\n\n"
            "Pay by card directly in Telegram — your data is protected."
        ),
        "invoice_error": "Failed to create invoice. Please try again.",
        "not_paid": "Payment not received yet. Wait a moment and check again.",
        "already_paid": "This order is already paid.",
        "payment_confirmed": (
            "✅ <b>Payment received</b>\n\n"
            "<b>{label}</b>\n"
            "Order: <code>#{order_id}</code>\n\n"
            "Your item will be delivered within 15 minutes."
        ),
        "delivery_msg": (
            "✅ <b>Payment confirmed</b>\n\n"
            "<b>{label}</b>\n"
            "Order: <code>#{order_id}</code>\n\n"
            "⏳ Delivery within 15 minutes.\n"
            "Questions? Contact support."
        ),
        "orders_empty": (
            "📋 <b>Orders</b>\n\n"
            "You have no orders yet.\n"
            "Buy Stars or Premium right now!"
        ),
        "orders_title": "📋 <b>Your Orders</b>",
        "support_text": (
            "💬 <b>Support</b>\n\n"
            "Write to us — we reply within 15 minutes."
        ),
        "order_done": (
            "✅ <b>Done!</b>\n\n"
            "<b>{label}</b>\n"
            "Order: <code>#{order_id}</code>\n\n"
            "Thank you for your purchase!"
        ),
        "btn_location":    "Continue →",
        "btn_stars":       "⭐  Telegram Stars",
        "btn_premium":     "💎  Telegram Premium",
        "btn_orders":      "📋  My Orders",
        "btn_support":     "💬  Support",
        "btn_show_all":    "Show all packs →",
        "btn_payment":     "Choose payment method →",
        "btn_pay_link":    "Go to payment →",
        "btn_paid":        "✅  I've paid",
        "btn_cancel":      "Cancel",
        "btn_back":        "← Back",
        "btn_main":        "← Main menu",
        "btn_buy_more":    "Buy more →",
        "btn_support_link":"Contact support →",
    },

    "uz": {
        "location_request": (
            "Davom etish uchun quyidagi tugmani bosing.\n"
            "Bu valyuta va tilni aniqlash uchun kerak."
        ),
        "welcome": (
            "⭐ <b>Stars & Premium</b>\n\n"
            "Eng yaxshi narxlarda rasmiy Telegram mahsulotlari.\n"
            "Tez · Xavfsiz · Butun dunyo uchun."
        ),
        "choose_product": (
            "⭐ <b>Stars & Premium</b>\n\n"
            "Nima sotib olmoqchisiz:"
        ),
        "stars_title": "⭐ <b>Telegram Stars</b>",
        "stars_desc": "Telegram ichida sovg'a, reaktsiya va xaridlar uchun ishlatiladi.",
        "stars_popular": "Mashhur to'plamlar:",
        "stars_all_title": "⭐ <b>Barcha Stars to'plamlari</b>",
        "stars_all_desc": "Fragment — Telegram rasmiy platformasidan.\n🔥 Eng mashhur to'plamlar.",
        "premium_title": "💎 <b>Telegram Premium</b>",
        "premium_desc": "Reklama yo'q · Maxsus stikerlar · Yuqori limitlar · Ustuvor qo'llab-quvvatlash.",
        "choose_pack": "To'plamni tanlang:",
        "product_stars": "⭐ <b>{amount} Stars</b>",
        "product_premium": "💎 <b>Premium · {amount} oy</b>",
        "product_price": "Narx: <b>{price}</b>",
        "choose_payment": "To'lov usulini tanlang:",
        "creating_invoice": "Hisob-faktura yaratilmoqda…",
        "invoice_sent": (
            "📩 Hisob-faktura yuborildi.\n\n"
            "Telegram ichida karta orqali to'lang — ma'lumotlaringiz himoyalangan."
        ),
        "invoice_error": "Hisob-faktura yaratib bo'lmadi. Qaytadan urinib ko'ring.",
        "not_paid": "To'lov hali kelmadi. Biroz kuting va qayta tekshiring.",
        "already_paid": "Bu buyurtma allaqachon to'langan.",
        "payment_confirmed": (
            "✅ <b>To'lov qabul qilindi</b>\n\n"
            "<b>{label}</b>\n"
            "Buyurtma: <code>#{order_id}</code>\n\n"
            "Mahsulot 15 daqiqa ichida beriladi."
        ),
        "delivery_msg": (
            "✅ <b>To'lov tasdiqlandi</b>\n\n"
            "<b>{label}</b>\n"
            "Buyurtma: <code>#{order_id}</code>\n\n"
            "⏳ 15 daqiqa ichida yetkazib beriladi.\n"
            "Savollar bo'lsa — qo'llab-quvvatlashga yozing."
        ),
        "orders_empty": (
            "📋 <b>Buyurtmalar</b>\n\n"
            "Hali buyurtmalar yo'q.\n"
            "Hoziroq Stars yoki Premium sotib oling!"
        ),
        "orders_title": "📋 <b>Sizning buyurtmalaringiz</b>",
        "support_text": (
            "💬 <b>Qo'llab-quvvatlash</b>\n\n"
            "Bizga yozing — 15 daqiqa ichida javob beramiz."
        ),
        "order_done": (
            "✅ <b>Tayyor!</b>\n\n"
            "<b>{label}</b>\n"
            "Buyurtma: <code>#{order_id}</code>\n\n"
            "Xarid uchun rahmat!"
        ),
        "btn_location":    "Davom etish →",
        "btn_stars":       "⭐  Telegram Stars",
        "btn_premium":     "💎  Telegram Premium",
        "btn_orders":      "📋  Buyurtmalarim",
        "btn_support":     "💬  Qo'llab-quvvatlash",
        "btn_show_all":    "Barcha to'plamlar →",
        "btn_payment":     "To'lov usulini tanlash →",
        "btn_pay_link":    "To'lovga o'tish →",
        "btn_paid":        "✅  To'ladim",
        "btn_cancel":      "Bekor qilish",
        "btn_back":        "← Orqaga",
        "btn_main":        "← Asosiy menyu",
        "btn_buy_more":    "Yana sotib olish →",
        "btn_support_link":"Qo'llab-quvvatlashga yozish →",
    },

    "tr": {
        "location_request": "Devam etmek için aşağıdaki butona bas.\nBu, para biriminizi ve dilinizi belirlemek için gereklidir.",
        "welcome": "⭐ <b>Stars & Premium</b>\n\nEn iyi fiyatlarla resmi Telegram ürünleri.\nHızlı · Güvenli · Dünya Geneli.",
        "choose_product": "⭐ <b>Stars & Premium</b>\n\nNe satın almak istiyorsun:",
        "stars_title": "⭐ <b>Telegram Stars</b>",
        "stars_desc": "Telegram içinde bahşiş, tepki ve satın almalar için kullanılır.",
        "stars_popular": "Popüler paketler:",
        "stars_all_title": "⭐ <b>Tüm Stars Paketleri</b>",
        "stars_all_desc": "Fragment — Telegram'ın resmi platformundan.\n🔥 En popüler paketler.",
        "premium_title": "💎 <b>Telegram Premium</b>",
        "premium_desc": "Reklamsız · Özel çıkartmalar · Yüksek limitler · Öncelikli destek.",
        "choose_pack": "Bir paket seç:",
        "product_stars": "⭐ <b>{amount} Stars</b>",
        "product_premium": "💎 <b>Premium · {amount} ay</b>",
        "product_price": "Fiyat: <b>{price}</b>",
        "choose_payment": "Ödeme yöntemi seç:",
        "creating_invoice": "Fatura oluşturuluyor…",
        "invoice_sent": "📩 Fatura yukarıda gönderildi.\n\nTelegram'da kartla öde — güvenli.",
        "invoice_error": "Fatura oluşturulamadı. Tekrar dene.",
        "not_paid": "Ödeme henüz alınmadı. Bekle ve tekrar kontrol et.",
        "already_paid": "Bu sipariş zaten ödendi.",
        "payment_confirmed": "✅ <b>Ödeme alındı</b>\n\n<b>{label}</b>\nSipariş: <code>#{order_id}</code>\n\nÜrününüz 15 dakika içinde teslim edilecek.",
        "delivery_msg": "✅ <b>Ödeme onaylandı</b>\n\n<b>{label}</b>\nSipariş: <code>#{order_id}</code>\n\n⏳ 15 dakika içinde teslim.",
        "orders_empty": "📋 <b>Siparişler</b>\n\nHenüz sipariş yok.\nHemen Stars veya Premium satın al!",
        "orders_title": "📋 <b>Siparişlerin</b>",
        "support_text": "💬 <b>Destek</b>\n\nBize yaz — 15 dakika içinde yanıt veririz.",
        "order_done": "✅ <b>Hazır!</b>\n\n<b>{label}</b>\nSipariş: <code>#{order_id}</code>\n\nTeşekkürler!",
        "btn_location": "Devam et →", "btn_stars": "⭐  Telegram Stars",
        "btn_premium": "💎  Telegram Premium", "btn_orders": "📋  Siparişlerim",
        "btn_support": "💬  Destek", "btn_show_all": "Tüm paketler →",
        "btn_payment": "Ödeme yöntemi seç →", "btn_pay_link": "Ödemeye git →",
        "btn_paid": "✅  Ödedim", "btn_cancel": "İptal",
        "btn_back": "← Geri", "btn_main": "← Ana menü",
        "btn_buy_more": "Daha fazla satın al →", "btn_support_link": "Destek yaz →",
    },

    "ar": {
        "location_request": "اضغط الزر أدناه للمتابعة.\nهذا لتحديد عملتك ولغتك.",
        "welcome": "⭐ <b>Stars & Premium</b>\n\nمنتجات Telegram الرسمية بأفضل الأسعار.\nسريع · آمن · لجميع أنحاء العالم.",
        "choose_product": "⭐ <b>Stars & Premium</b>\n\nاختر ما تريد شراءه:",
        "stars_title": "⭐ <b>Telegram Stars</b>",
        "stars_desc": "تستخدم للإكراميات والتفاعلات والمشتريات داخل Telegram.",
        "stars_popular": "الحزم الشائعة:",
        "stars_all_title": "⭐ <b>جميع حزم Stars</b>",
        "stars_all_desc": "من Fragment — المنصة الرسمية لـ Telegram.\n🔥 الحزم الأكثر شعبية.",
        "premium_title": "💎 <b>Telegram Premium</b>",
        "premium_desc": "بدون إعلانات · ملصقات حصرية · حدود أعلى · دعم ذو أولوية.",
        "choose_pack": "اختر حزمة:",
        "product_stars": "⭐ <b>{amount} Stars</b>",
        "product_premium": "💎 <b>Premium · {amount} أشهر</b>",
        "product_price": "السعر: <b>{price}</b>",
        "choose_payment": "اختر طريقة الدفع:",
        "creating_invoice": "جارٍ إنشاء الفاتورة…",
        "invoice_sent": "📩 تم إرسال الفاتورة أعلاه.\n\nادفع بالبطاقة مباشرة في Telegram — بياناتك محمية.",
        "invoice_error": "فشل إنشاء الفاتورة. حاول مرة أخرى.",
        "not_paid": "لم يتم استلام الدفع بعد. انتظر قليلاً وتحقق مرة أخرى.",
        "already_paid": "تم دفع هذا الطلب بالفعل.",
        "payment_confirmed": "✅ <b>تم استلام الدفع</b>\n\n<b>{label}</b>\nالطلب: <code>#{order_id}</code>\n\nسيتم تسليم منتجك خلال 15 دقيقة.",
        "delivery_msg": "✅ <b>تم تأكيد الدفع</b>\n\n<b>{label}</b>\nالطلب: <code>#{order_id}</code>\n\n⏳ التسليم خلال 15 دقيقة.",
        "orders_empty": "📋 <b>الطلبات</b>\n\nلا توجد طلبات بعد.\nاشتر Stars أو Premium الآن!",
        "orders_title": "📋 <b>طلباتك</b>",
        "support_text": "💬 <b>الدعم</b>\n\nاكتب لنا — نرد خلال 15 دقيقة.",
        "order_done": "✅ <b>تم!</b>\n\n<b>{label}</b>\nالطلب: <code>#{order_id}</code>\n\nشكراً لشرائك!",
        "btn_location": "متابعة →", "btn_stars": "⭐  Telegram Stars",
        "btn_premium": "💎  Telegram Premium", "btn_orders": "📋  طلباتي",
        "btn_support": "💬  الدعم", "btn_show_all": "عرض جميع الحزم →",
        "btn_payment": "اختر طريقة الدفع →", "btn_pay_link": "الذهاب للدفع →",
        "btn_paid": "✅  دفعت", "btn_cancel": "إلغاء",
        "btn_back": "→ رجوع", "btn_main": "→ القائمة الرئيسية",
        "btn_buy_more": "شراء المزيد →", "btn_support_link": "التواصل مع الدعم →",
    },
}

# Добавляем uk, de, fr, es с fallback на en для недостающих ключей
_EXTRA = {
    "uk": {
        "location_request": "Натисни кнопку нижче, щоб продовжити.\nЦе потрібно для визначення валюти та мови.",
        "welcome": "⭐ <b>Stars & Premium</b>\n\nОфіційні товари Telegram за найкращими цінами.\nШвидко · Безпечно · Для всього світу.",
        "choose_product": "⭐ <b>Stars & Premium</b>\n\nОбери, що хочеш купити:",
        "stars_popular": "Популярні пакети:",
        "stars_all_desc": "Джерело — Fragment, офіційна платформа Telegram.\n🔥 Найпопулярніші пакети.",
        "premium_desc": "Без реклами · Ексклюзивні стікери · Вищі ліміти · Пріоритетна підтримка.",
        "product_stars": "⭐ <b>{amount} Stars</b>",
        "product_premium": "💎 <b>Premium · {amount} міс.</b>",
        "product_price": "Ціна: <b>{price}</b>",
        "btn_location": "Продовжити →", "btn_stars": "⭐  Telegram Stars",
        "btn_premium": "💎  Telegram Premium", "btn_orders": "📋  Мої замовлення",
        "btn_support": "💬  Підтримка", "btn_show_all": "Всі пакети →",
        "btn_payment": "Обрати спосіб оплати →", "btn_pay_link": "Перейти до оплати →",
        "btn_paid": "✅  Я оплатив", "btn_cancel": "Скасувати",
        "btn_back": "← Назад", "btn_main": "← Головне меню",
        "btn_buy_more": "Купити ще →", "btn_support_link": "Написати в підтримку →",
    },
    "de": {
        "location_request": "Drücke den Button unten, um fortzufahren.\nDies hilft uns, deine Währung und Sprache zu erkennen.",
        "welcome": "⭐ <b>Stars & Premium</b>\n\nOffizielle Telegram-Produkte zu besten Preisen.\nSchnell · Sicher · Weltweit.",
        "choose_product": "⭐ <b>Stars & Premium</b>\n\nWähle, was du kaufen möchtest:",
        "stars_popular": "Beliebte Pakete:",
        "stars_all_desc": "Von Fragment — Telegrams offizielle Plattform.\n🔥 Beliebteste Pakete.",
        "premium_desc": "Keine Werbung · Exklusive Sticker · Höhere Limits · Prioritätssupport.",
        "product_stars": "⭐ <b>{amount} Stars</b>",
        "product_premium": "💎 <b>Premium · {amount} Monate</b>",
        "product_price": "Preis: <b>{price}</b>",
        "btn_location": "Weiter →", "btn_stars": "⭐  Telegram Stars",
        "btn_premium": "💎  Telegram Premium", "btn_orders": "📋  Meine Bestellungen",
        "btn_support": "💬  Support", "btn_show_all": "Alle Pakete →",
        "btn_payment": "Zahlungsmethode wählen →", "btn_pay_link": "Zur Zahlung →",
        "btn_paid": "✅  Ich habe bezahlt", "btn_cancel": "Abbrechen",
        "btn_back": "← Zurück", "btn_main": "← Hauptmenü",
        "btn_buy_more": "Mehr kaufen →", "btn_support_link": "Support kontaktieren →",
    },
    "fr": {
        "location_request": "Appuie sur le bouton ci-dessous pour continuer.\nCela nous aide à détecter ta devise et ta langue.",
        "welcome": "⭐ <b>Stars & Premium</b>\n\nProduits Telegram officiels aux meilleurs prix.\nRapide · Sécurisé · Mondial.",
        "choose_product": "⭐ <b>Stars & Premium</b>\n\nChoisis ce que tu veux acheter:",
        "stars_popular": "Packs populaires:",
        "stars_all_desc": "De Fragment — la plateforme officielle de Telegram.\n🔥 Les packs les plus populaires.",
        "premium_desc": "Sans pub · Stickers exclusifs · Limites augmentées · Support prioritaire.",
        "product_stars": "⭐ <b>{amount} Stars</b>",
        "product_premium": "💎 <b>Premium · {amount} mois</b>",
        "product_price": "Prix: <b>{price}</b>",
        "btn_location": "Continuer →", "btn_stars": "⭐  Telegram Stars",
        "btn_premium": "💎  Telegram Premium", "btn_orders": "📋  Mes commandes",
        "btn_support": "💬  Support", "btn_show_all": "Tous les packs →",
        "btn_payment": "Choisir le paiement →", "btn_pay_link": "Aller au paiement →",
        "btn_paid": "✅  J'ai payé", "btn_cancel": "Annuler",
        "btn_back": "← Retour", "btn_main": "← Menu principal",
        "btn_buy_more": "Acheter encore →", "btn_support_link": "Contacter le support →",
    },
    "es": {
        "location_request": "Pulsa el botón de abajo para continuar.\nEsto nos ayuda a detectar tu moneda e idioma.",
        "welcome": "⭐ <b>Stars & Premium</b>\n\nProductos oficiales de Telegram a los mejores precios.\nRápido · Seguro · Mundial.",
        "choose_product": "⭐ <b>Stars & Premium</b>\n\nElige lo que quieres comprar:",
        "stars_popular": "Packs populares:",
        "stars_all_desc": "De Fragment — la plataforma oficial de Telegram.\n🔥 Los packs más populares.",
        "premium_desc": "Sin anuncios · Stickers exclusivos · Límites altos · Soporte prioritario.",
        "product_stars": "⭐ <b>{amount} Stars</b>",
        "product_premium": "💎 <b>Premium · {amount} meses</b>",
        "product_price": "Precio: <b>{price}</b>",
        "btn_location": "Continuar →", "btn_stars": "⭐  Telegram Stars",
        "btn_premium": "💎  Telegram Premium", "btn_orders": "📋  Mis pedidos",
        "btn_support": "💬  Soporte", "btn_show_all": "Ver todos los packs →",
        "btn_payment": "Elegir pago →", "btn_pay_link": "Ir al pago →",
        "btn_paid": "✅  Ya pagué", "btn_cancel": "Cancelar",
        "btn_back": "← Volver", "btn_main": "← Menú principal",
        "btn_buy_more": "Comprar más →", "btn_support_link": "Contactar soporte →",
    },
}

# Добавляем в основной словарь с наследованием от en
for _lang, _overrides in _EXTRA.items():
    TEXTS[_lang] = {**TEXTS["en"], **_overrides}

SUPPORTED_LANGS = set(TEXTS.keys())


def t(key: str, lang: str, **kwargs) -> str:
    """Возвращает текст. Fallback → en → key."""
    lang = lang if lang in SUPPORTED_LANGS else "en"
    text = TEXTS[lang].get(key) or TEXTS["en"].get(key, key)
    if kwargs:
        try:
            text = text.format(**kwargs)
        except (KeyError, ValueError):
            pass
    return text

# Патч — добавляем новые ключи во все языки
_NEW_KEYS = {
    "ru": {
        "btn_skip":       "Пропустить",
        "btn_ref":        "👥  Рефералы",
        "btn_promo":      "🎟  Ввести промокод",
        "btn_skip_promo": "Пропустить →",
        "save_badge":     "Экономия {pct}",
        "promo_enter":    "Введи промокод:",
        "promo_ok":       "✅ Промокод применён · скидка {pct}%\nЦена: <b>{price}</b>",
        "promo_invalid":  "❌ Промокод недействителен.",
        "antifrod":       "Слишком много заказов. Попробуй позже.",
        "check_sent":     "Заявка отправлена. Ожидай подтверждения.",
        "pay_instruction":"👇 Нажми кнопку и оплати. После оплаты нажми «Я оплатил».",
        "ref_info":       (
            "👥 <b>Реферальная программа</b>\n\n"
            "Приглашай друзей и получай <b>{pct}%</b> с каждой их покупки.\n\n"
            "🔗 Твоя ссылка:\n<code>{link}</code>\n\n"
            "👤 Приглашено: <b>{count}</b>\n"
            "💰 Заработано: <b>${earned}</b>"
        ),
        "ref_earned":     "🎉 +${amount} — {name} сделал покупку по твоей ссылке!",
    },
    "en": {
        "btn_skip":       "Skip",
        "btn_ref":        "👥  Referrals",
        "btn_promo":      "🎟  Enter promo code",
        "btn_skip_promo": "Skip →",
        "save_badge":     "Save {pct}",
        "promo_enter":    "Enter promo code:",
        "promo_ok":       "✅ Promo applied · {pct}% discount\nPrice: <b>{price}</b>",
        "promo_invalid":  "❌ Invalid promo code.",
        "antifrod":       "Too many orders. Please try later.",
        "check_sent":     "Request sent. Awaiting confirmation.",
        "pay_instruction":"👇 Click the button and pay. Then click «I've paid».",
        "ref_info":       (
            "👥 <b>Referral Program</b>\n\n"
            "Invite friends and earn <b>{pct}%</b> from their purchases.\n\n"
            "🔗 Your link:\n<code>{link}</code>\n\n"
            "👤 Referred: <b>{count}</b>\n"
            "💰 Earned: <b>${earned}</b>"
        ),
        "ref_earned":     "🎉 +${amount} — {name} made a purchase via your link!",
    },
    "uz": {
        "btn_skip":       "O'tkazib yuborish",
        "btn_ref":        "👥  Referallar",
        "btn_promo":      "🎟  Promo kod",
        "btn_skip_promo": "O'tkazib yuborish →",
        "save_badge":     "Tejash {pct}",
        "promo_enter":    "Promo kodni kiriting:",
        "promo_ok":       "✅ Promo kod qo'llandi · {pct}% chegirma\nNarx: <b>{price}</b>",
        "promo_invalid":  "❌ Promo kod yaroqsiz.",
        "antifrod":       "Juda ko'p buyurtma. Keyinroq urinib ko'ring.",
        "check_sent":     "So'rov yuborildi. Tasdiqlashni kuting.",
        "pay_instruction":"👇 Tugmani bosing va to'lang. To'lovdan so'ng «To'ladim» tugmasini bosing.",
        "ref_info":       (
            "👥 <b>Referal dasturi</b>\n\n"
            "Do'stlarni taklif qiling va ularning har bir xarididan <b>{pct}%</b> oling.\n\n"
            "🔗 Sizning havolangiz:\n<code>{link}</code>\n\n"
            "👤 Taklif qilingan: <b>{count}</b>\n"
            "💰 Ishlab topildi: <b>${earned}</b>"
        ),
        "ref_earned":     "🎉 +${amount} — {name} sizning havolangiz orqali xarid qildi!",
    },
}

# Применяем новые ключи
for _lang_code, _keys in _NEW_KEYS.items():
    if _lang_code in TEXTS:
        TEXTS[_lang_code].update(_keys)

# Для остальных языков — берём из en как fallback
for _lang_code in list(TEXTS.keys()):
    if _lang_code not in _NEW_KEYS:
        for _key, _val in _NEW_KEYS["en"].items():
            TEXTS[_lang_code].setdefault(_key, _val)

SUPPORTED_LANGS = set(TEXTS.keys())

# ── Ключи для автовыдачи ──────────────────────────────────────────────────────
_AUTO_KEYS = {
    "ru": {
        "delivery_auto": (
            "🎉 <b>Готово!</b>\n\n"
            "<b>{label}</b> успешно отправлены на твой аккаунт!\n"
            "Заказ: <code>#{order_id}</code>\n\n"
            "Спасибо за покупку 🙏"
        ),
        "delivery_msg": (
            "✅ <b>Оплата подтверждена</b>\n\n"
            "<b>{label}</b>\n"
            "Заказ: <code>#{order_id}</code>\n\n"
            "⏳ Выдача в течение 15 минут.\n"
            "Вопросы — напиши в поддержку."
        ),
        "order_done": (
            "✅ <b>Готово!</b>\n\n"
            "<b>{label}</b>\n"
            "Заказ: <code>#{order_id}</code>\n\n"
            "Спасибо за покупку!"
        ),
    },
    "en": {
        "delivery_auto": (
            "🎉 <b>Done!</b>\n\n"
            "<b>{label}</b> have been sent to your account!\n"
            "Order: <code>#{order_id}</code>\n\n"
            "Thank you for your purchase 🙏"
        ),
        "delivery_msg": (
            "✅ <b>Payment confirmed</b>\n\n"
            "<b>{label}</b>\n"
            "Order: <code>#{order_id}</code>\n\n"
            "⏳ Delivery within 15 minutes.\n"
            "Questions? Contact support."
        ),
        "order_done": (
            "✅ <b>Done!</b>\n\n"
            "<b>{label}</b>\n"
            "Order: <code>#{order_id}</code>\n\n"
            "Thank you for your purchase!"
        ),
    },
    "uz": {
        "delivery_auto": (
            "🎉 <b>Tayyor!</b>\n\n"
            "<b>{label}</b> hisobingizga muvaffaqiyatli yuborildi!\n"
            "Buyurtma: <code>#{order_id}</code>\n\n"
            "Xarid uchun rahmat 🙏"
        ),
        "delivery_msg": (
            "✅ <b>To'lov tasdiqlandi</b>\n\n"
            "<b>{label}</b>\n"
            "Buyurtma: <code>#{order_id}</code>\n\n"
            "⏳ 15 daqiqa ichida yetkazib beriladi.\n"
            "Savollar bo'lsa — qo'llab-quvvatlashga yozing."
        ),
        "order_done": (
            "✅ <b>Tayyor!</b>\n\n"
            "<b>{label}</b>\n"
            "Buyurtma: <code>#{order_id}</code>\n\n"
            "Xarid uchun rahmat!"
        ),
    },
}

for _lc, _keys in _AUTO_KEYS.items():
    if _lc in TEXTS:
        TEXTS[_lc].update(_keys)

# Для остальных языков — fallback на en
for _lc in list(TEXTS.keys()):
    if _lc not in _AUTO_KEYS:
        for _k, _v in _AUTO_KEYS["en"].items():
            TEXTS[_lc].setdefault(_k, _v)

SUPPORTED_LANGS = set(TEXTS.keys())
