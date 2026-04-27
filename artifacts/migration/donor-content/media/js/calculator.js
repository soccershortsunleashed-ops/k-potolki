(function ($) {
  Drupal.behaviors.Calculator = {
    attach : function(context, settings) {
	
	$("#calculator div#image div.ceiling div.image-bg").hide();
	
	function numFormat(n, d, s) { if (arguments.length == 2) { s = " "; } if (arguments.length == 1) { s = " "; d = "."; } n = n.toString(); a = n.split(d); x = a[0]; y = a[1]; z = ""; if (typeof(x) != "undefined") { for (i=x.length-1;i>=0;i--) z += x.charAt(i); z = z.replace(/(\d{3})/g, "$1" + s); if (z.slice(-s.length) == s) z = z.slice(0, -s.length); x = ""; for (i=z.length-1;i>=0;i--) x += z.charAt(i); if (typeof(y) != "undefined" && y.length > 0) x += d + y; } return x; }
    
	
    function change_top(color){
        $("#svg_9").attr("fill",color);
    }
    function change_bottom(color){
        $("#svg_10").attr("fill",color);
    }
    function change_middle(color){
        $(".walls .color-bg").css("background",color);
    }
    
        $("#calculator div#tabs a.tab").click(function(e){
			
            if(e.preventDefault) e.preventDefault();
			
            $("#calculator div#tabs a.tab").removeClass("active");
			
            $(this).addClass("active");
			
            $("#calculator div#tabs div.colors").hide();
			
            id = "#"+$(this).data("id");
			
            $(id).show();
      
            $(id+" span").eq(0).click();
            
            $("input[name=type]").val($(this).text());
            
            $("#ploshad").data("price",$(this).data("price")).keyup();
            
            return false;
        });
        
        $("#calculator div#tabs div.colors span").click(function(){
            
            $("#calculator div#image div.ceiling div.image-bg").hide();
            
            id = "#"+$("#calculator div#tabs a.active").data("id")

            $("#ploshad").data("price",$("#calculator div#tabs a.active").data("price")).keyup();
            
            $("#calculator div#image div.ceiling div.bg-contr").hide();
			
            if (id == "#tabs-1") $(".matte-bg").show();
            if (id == "#tabs-2") $(".glose-bg").show();
            if (id == "#tabs-3") $(".satin-bg").show();
            
            $("input[name=color_potolok]").val($(this).data("color"));
            
            $("#calculator div#image div.color-bg").removeClass("active");
            $(this).addClass("active");
            change_top($(this).css("background-color"));
        });
        
        $("#calculator div#images span.n1").click(function(){
            $("#calculator div#image div.ceiling div.bg-contr").hide();
            $("#calculator div#image div.ceiling div.image-bg").show();
            $("#ploshad").data("price",$(this).data("price")).keyup();  
            
            $("input[name=type]").val($(this).find("div").text());
              
        });
        
        $("#calculator div#wall-color div.colors span").click(function(){
            $("#calculator div#wall-color div.colors span").removeClass("active");
            $(this).addClass("active");
            $("input[name=color_left]").val($(this).data("color"));
            change_middle($(this).css("background-color"));
        });
        
        $("#calculator div#floor-color div.colors span").click(function(){
            $("#calculator div#floor-color div.colors span").removeClass("active");
            $(this).addClass("active");
            $("input[name=color_bottom]").val($(this).data("color"));
            change_bottom($(this).css("background-color"));
        });
        
        $("#calculator div#params input").keyup(function(){
        
        if ($("#calculator div#params input#ploshad").val()=="") ploshad = 0; else ploshad = $("#calculator div#params input#ploshad").val();
        if ($("#calculator div#params input#ugol").val()=="") ugol = 0; else ugol = $("#calculator div#params input#ugol").val();       
        if ($("#calculator div#params input#kafel").val()=="") kafel = 0; else kafel = $("#calculator div#params input#kafel").val();
        if ($("#calculator div#params input#trub").val()=="") trub = 0; else trub = $("#calculator div#params input#trub").val();
        if ($("#calculator div#params input#lustr").val()=="") lustr = 0; else lustr = $("#calculator div#params input#lustr").val();
        if ($("#calculator div#params input#svet").val()=="") svet = 0; else svet = $("#calculator div#params input#svet").val();
        if ($("#calculator div#params input#gard").val()=="") gard = 0; else gard = $("#calculator div#params input#gard").val();
		
		
		sum = ploshad * $("#calculator div#params input#ploshad").data("price") + ugol * $("#calculator div#params input#ugol").data("price") + kafel * $("#calculator div#params input#kafel").data("price");
        sum = sum + trub * $("#calculator div#params input#trub").data("price") + lustr * $("#calculator div#params input#lustr").data("price") + svet * $("#calculator div#params input#svet").data("price");
        sum = sum + gard * $("#calculator div#params input#gard").data("price");
        $("#calculator div#sub div.price").text(numFormat(sum));
        $("input[name=summa]").val(numFormat(sum));

		
		});

    }
  };
})(jQuery);