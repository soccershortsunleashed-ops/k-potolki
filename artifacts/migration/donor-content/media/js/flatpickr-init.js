;(function ($) {
	Drupal.behaviors.almaFlatpickr = {
		attach: function (context) {
			if (typeof window.flatpickr !== 'function') return

			$('#edit-submitted-data-zvonka', context)
				.once('fp-date')
				.each(function () {
					flatpickr(this, {
						dateFormat: 'Y-m-d',
						enableTime: false,
						locale: 'ru',
						disableMobile: true, // <-- ключевой флаг
					})
				})

			$('#edit-submitted-vremya-zvonka', context)
				.once('fp-time')
				.each(function () {
					flatpickr(this, {
						noCalendar: true,
						enableTime: true,
						dateFormat: 'H:i',
						time_24hr: true,
						locale: 'ru',
						disableMobile: true, // <-- ключевой флаг
					})
				})
		},
	}
})(jQuery)
