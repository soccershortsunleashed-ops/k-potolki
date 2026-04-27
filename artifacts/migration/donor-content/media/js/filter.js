jQuery(document).ready(function ($) {
  var ploshchad = $("input#edit-submitted-ploshchad").val();
  var uglov = $("input#edit-submitted-uglov").val();
  var svetilnikov = $("input#edit-submitted-svetilnikov").val();

  price = 600 * ploshchad + 150 * uglov + 500 * svetilnikov;

  $(".cena_polotka strong").text(price);
  $(".cena_potolka_v_rassrochku strong").text(price * 0.2);

  $(
    "input#edit-submitted-ploshchad, input#edit-submitted-uglov, input#edit-submitted-svetilnikov"
  ).bind("change", function () {
    var ploshchad = $("input#edit-submitted-ploshchad").val();
    var uglov = $("input#edit-submitted-uglov").val();
    var svetilnikov = $("input#edit-submitted-svetilnikov").val();

    price = 600 * ploshchad + 150 * uglov + 500 * svetilnikov;

    $(".cena_polotka strong").text(price);
    $(".cena_potolka_v_rassrochku strong").text(price * 0.2);
  });

  $(".call").magnificPopup({
    type: "inline",
    closeBtnInside: true,
    fixedContentPos: false,
    callbacks: {
      open: function () {
        jQuery("body").addClass("noscroll");
        var title = $.magnificPopup.instance.st.el.text().trim();
        if ($("#call .popup-title").length === 0) {
          $("#call").prepend('<h2 class="popup-title"></h2>');
        }
        $("#call .popup-title").text(title);
      },
      close: function () {
        jQuery("body").removeClass("noscroll");
      },
    },
  });

  $('.call_header').magnificPopup({
		type: 'inline',
		closeBtnInside: true,
		fixedContentPos: false,
		callbacks: {
			open: function () {
				jQuery('body').addClass('noscroll')
				var title = $.magnificPopup.instance.st.el.text().trim()
				if ($('#call-header .popup-title').length === 0) {
					$('#call-header').prepend('<h2 class="popup-title"></h2>')
				}
				$('#call-header .popup-title').text(title)
			},
			close: function () {
				jQuery('body').removeClass('noscroll')
			},
		},
	})


  $("#popupWrapper").click(function (event) {
    if (event.target.id == "popupWrapper") {
      $("#popupWrapper").fadeOut(300);
      return false;
    }
  });

  $(".closeForm").click(function () {
    $("#popupWrapper").fadeOut(300);
    return false;
  });

  setTimeout(function () {
    $("#popupWrapper").fadeOut("fast");
    //window.history.pushState({}, document.title, window.location.href.split('?')[0]);
  }, 4000);

  //Меню
  $("a#pull").click(function () {
    $(this).toggleClass("open");
    $(".mobile-menu-wrapper").slideToggle(300);
  });

  $(".mobile-menu ul.menu > li.expanded").append(
    '<span class="glyphicon"></span>'
  );
  $(".mobile-menu ul.menu > li.expanded ul.menu").hide();
  $("li.expanded").addClass("mob");

  // Назначаем обработчик на все li.expanded (в любом уровне меню)
  $(".mobile-menu").on("click", "li.expanded", function (e) {
    // Игнорируем клик по ссылкам — чтобы не мешать переходам
    if ($(e.target).is("a")) return;

    // Останавливаем всплытие события вверх (чтобы родитель не схлопывался)
    e.stopPropagation();

    // Переключаем вложенное меню
    $(this).children("ul.menu").slideToggle(300);

    // Вращаем стрелочку
    $(this).children(".glyphicon").toggleClass("active");
  });
});
