(function ($) {
  Drupal.behaviors.Wf = {
    attach : function(context, settings) {
    
   $("div#bloc-home div.form-inner div#webform-component-vashe-imya input#edit-submitted-vashe-imya").focus(function(){ 
       $("div#bloc-home div.form-inner div#webform-component-vashe-imya label").css("display","none");
     });   
   
   $("div#bloc-home div.form-inner div#webform-component-vash-telefon input#edit-submitted-vash-telefon").focus(function(){ 
       $("div#bloc-home div.form-inner div#webform-component-vash-telefon label").css("display","none");
     });


   $("#webform-client-form-954 #webform-component-vashe-imya label").css("display","none");
   $("#webform-client-form-954 #webform-component-vash-telefon label").css("display","none");

   $("#webform-client-form-954 #webform-component-vashe-imya input").attr('placeholder','Ваше имя');
   $("#webform-client-form-954 #webform-component-vash-telefon input").attr('placeholder','Ваш телефон');
   
    }
  };
})(jQuery);
