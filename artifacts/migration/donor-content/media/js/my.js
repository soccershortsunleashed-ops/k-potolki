jQuery(document).ready(function (jQuery) {
  function numFormat(n, sep = " ") {
    return n
      .toString()
      .replace(/\B(?=(\d{3})+(?!\d))/g, match => sep);
  }

  function change_top(color) {
    jQuery("#svg_9").attr("fill", color);
  }
  function change_bottom(color) {
    jQuery("#svg_10").attr("fill", color);
  }
  function change_middle(color) {
    jQuery(".walls .color-bg").css("background", color);
  }

  jQuery(".selection a").click(function (e) {
    if (e.preventDefault) e.preventDefault();
    jQuery(".selection a").removeClass("active");
    jQuery(this).addClass("active");
    jQuery(".toppp .colours").hide();
    id = "#" + jQuery(this).data("id");
    jQuery(id).show();

    jQuery(id + " span")
      .eq(0)
      .click();

    jQuery("input[name=type]").val(jQuery(this).text());

    jQuery("#ploshad").data("price", jQuery(this).data("price")).keyup();

    return false;
  });

  jQuery(".toppp .colours span").click(function () {
    jQuery(".image-bg").hide();

    id = "#" + jQuery(".selection a.active").data("id");

    jQuery("#ploshad")
      .data("price", jQuery(".selection a.active").data("price"))
      .keyup();

    jQuery(".bg-contr").hide();
    if (id == "#tabs-1") jQuery(".glose-bg").show();
    if (id == "#tabs-2") jQuery(".matte-bg").show();
    if (id == "#tabs-3") jQuery(".satin-bg").show();

    jQuery("input[name=color_potolok]").val(jQuery(this).data("color"));

    jQuery(".toppp .colours span").removeClass("active");
    jQuery(this).addClass("active");
    change_top(jQuery(this).css("background-color"));
  });

  jQuery(".images .n1").click(function () {
    jQuery(".bg-contr").hide();
    jQuery(".image-bg").show();
    jQuery("#ploshad").data("price", jQuery(this).data("price")).keyup();

    jQuery("input[name=type]").val(jQuery(this).find("div").text());
  });

  jQuery(".left .colours span").click(function () {
    jQuery(".left .colours span").removeClass("active");
    jQuery(this).addClass("active");
    jQuery("input[name=color_left]").val(jQuery(this).data("color"));
    change_middle(jQuery(this).css("background-color"));
  });

  jQuery(".right .colours span").click(function () {
    jQuery(".right .colours span").removeClass("active");
    jQuery(this).addClass("active");
    jQuery("input[name=color_bottom]").val(jQuery(this).data("color"));
    change_bottom(jQuery(this).css("background-color"));
  });

  jQuery("#get_sum input").keyup(function () {
    if (jQuery("#ploshad").val() == "") ploshad = 0;
    else ploshad = jQuery("#ploshad").val();
    if (jQuery("#ugol").val() == "") ugol = 0;
    else ugol = jQuery("#ugol").val();
    if (jQuery("#kafel").val() == "") kafel = 0;
    else kafel = jQuery("#kafel").val();
    if (jQuery("#trub").val() == "") trub = 0;
    else trub = jQuery("#trub").val();
    if (jQuery("#lustr").val() == "") lustr = 0;
    else lustr = jQuery("#lustr").val();
    if (jQuery("#svet").val() == "") svet = 0;
    else svet = jQuery("#svet").val();
    if (jQuery("#gard").val() == "") gard = 0;
    else gard = jQuery("#gard").val();

    sum =
      ploshad * jQuery("#ploshad").data("price") +
      ugol * jQuery("#ugol").data("price") +
      kafel * jQuery("#kafel").data("price");
    sum =
      sum +
      trub * jQuery("#trub").data("price") +
      lustr * jQuery("#lustr").data("price") +
      svet * jQuery("#svet").data("price");
    sum = sum + gard * jQuery("#gard").data("price");
    jQuery(".price1").text(numFormat(sum));
    jQuery("input[name=summa]").val(numFormat(sum));
  });
});

jQuery(".slick.front-banner").slick({
  infinite: true,
  slidesToShow: 3,
  slidesToScroll: 3,
});

jQuery(function () {
  // Click Event
  jQuery(".tabs li").click(function () {
    // Allow for multiple tabs
    var jQuerythis = jQuery(this).closest(".tabs");
    // Remove & add .active class
    jQuerythis.find("li").removeClass("active");
    jQuery(this).addClass("active");
    // Display the proper content
    var jQuerytab = jQuery(this).index();
    jQuerythis
      .find("> div")
      .removeClass("visible")
      .eq(jQuerytab)
      .addClass("visible")
      .find(".tbl")
      .fadeIn(1000);
  });
});

jQuery(document).ready(function () {
  jQuery(".movie-desc .text").append(
    '<span class="read_more btn btn-red">Читать далее</span>'
  );
  jQuery(".movie-desc .read").append(
    '<span class="hidden btn btn-red">Свернуть</span>'
  );
  jQuery(".movie-desc .read_more").click(function () {
    jQuery(".movie-desc .read").slideDown(100);
    jQuery(this).hide();
    jQuery(".movie-desc .hidden").show(100);
  });
  jQuery(".movie-desc .hidden").click(function () {
    jQuery(".movie-desc .read").slideUp(100);
    jQuery(this).hide();
    jQuery(".movie-desc .read_more").show(100);
  });
});
