/**
 * @file
 *   Unlock protected forms by resetting the form action to the path that
 *   it should be, only if the current user is verified to be human.
 */
(function ($) {
  Drupal.antibot = {};

  Drupal.behaviors.antibot = {
    attach: function (context) {
      // Assume the user is not human, despite JS being enabled.
      Drupal.settings.antibot.human = false;

      // Wait for a mouse to move, indicating they are human.
      $('body').mousemove(function() {
        // Unlock the forms.
        Drupal.antibot.unlockForms();
      });

      // Wait for a touch move event, indicating that they are human.
      $('body').bind('touchmove', function() {
        // Unlock the forms.
        Drupal.antibot.unlockForms();
      });

      // A tab or enter key pressed can also indicate they are human.
      $('body').keydown(function(e) {
        if ((e.keyCode == 9) || (e.keyCode == 13)) {
          // Unlock the forms.
          Drupal.antibot.unlockForms();
        }
      });
    }
  };

  /**
   * Revert the action on the protected forms to what it was originally
   * set to.
   */
  Drupal.antibot.unlockForms = function() {
    // Act only if we haven't yet verified this user as being human.
    if (!Drupal.settings.antibot.human) {
      // Iterate all antibot forms that we need to unlock.
      for (var id in Drupal.settings.antibot.forms) {
        // Switch the action to the original value.
        $('form#' + id).attr('action', Drupal.settings.antibot.forms[id].action);

        // Check if a key is required.
        if (Drupal.settings.antibot.forms[id].key) {
          // Inject the key value.
          $('form#' + id).find('input[name="antibot_key"]').val(Drupal.settings.antibot.forms[id].key);
        }
      }
      // Mark this user as being human.
      Drupal.settings.antibot.human = true;
    }
  };

})(jQuery);





// Создаем функцию, выполняемую после загрузки всего документа
/*
jQuery(function(){
  
  // Вставляем алгоритм хеширования, т.к. в JavaScript нет встроенной функции для этих нужд
  var MD5=function(d){d=unescape(encodeURIComponent(d));result=M(V(Y(X(d),8*d.length)));return result.toLowerCase()};function M(d){for(var _,m="0123456789ABCDEF",f="",r=0;r<d.length;r++)_=d.charCodeAt(r),f+=m.charAt(_>>>4&15)+m.charAt(15&_);return f}function X(d){for(var _=Array(d.length>>2),m=0;m<_.length;m++)_[m]=0;for(m=0;m<8*d.length;m+=8)_[m>>5]|=(255&d.charCodeAt(m/8))<<m%32;return _}function V(d){for(var _="",m=0;m<32*d.length;m+=8)_+=String.fromCharCode(d[m>>5]>>>m%32&255);return _}function Y(d,_){d[_>>5]|=128<<_%32,d[14+(_+64>>>9<<4)]=_;for(var m=1732584193,f=-271733879,r=-1732584194,i=271733878,n=0;n<d.length;n+=16){var h=m,t=f,g=r,e=i;f=md5_ii(f=md5_ii(f=md5_ii(f=md5_ii(f=md5_hh(f=md5_hh(f=md5_hh(f=md5_hh(f=md5_gg(f=md5_gg(f=md5_gg(f=md5_gg(f=md5_ff(f=md5_ff(f=md5_ff(f=md5_ff(f,r=md5_ff(r,i=md5_ff(i,m=md5_ff(m,f,r,i,d[n+0],7,-680876936),f,r,d[n+1],12,-389564586),m,f,d[n+2],17,606105819),i,m,d[n+3],22,-1044525330),r=md5_ff(r,i=md5_ff(i,m=md5_ff(m,f,r,i,d[n+4],7,-176418897),f,r,d[n+5],12,1200080426),m,f,d[n+6],17,-1473231341),i,m,d[n+7],22,-45705983),r=md5_ff(r,i=md5_ff(i,m=md5_ff(m,f,r,i,d[n+8],7,1770035416),f,r,d[n+9],12,-1958414417),m,f,d[n+10],17,-42063),i,m,d[n+11],22,-1990404162),r=md5_ff(r,i=md5_ff(i,m=md5_ff(m,f,r,i,d[n+12],7,1804603682),f,r,d[n+13],12,-40341101),m,f,d[n+14],17,-1502002290),i,m,d[n+15],22,1236535329),r=md5_gg(r,i=md5_gg(i,m=md5_gg(m,f,r,i,d[n+1],5,-165796510),f,r,d[n+6],9,-1069501632),m,f,d[n+11],14,643717713),i,m,d[n+0],20,-373897302),r=md5_gg(r,i=md5_gg(i,m=md5_gg(m,f,r,i,d[n+5],5,-701558691),f,r,d[n+10],9,38016083),m,f,d[n+15],14,-660478335),i,m,d[n+4],20,-405537848),r=md5_gg(r,i=md5_gg(i,m=md5_gg(m,f,r,i,d[n+9],5,568446438),f,r,d[n+14],9,-1019803690),m,f,d[n+3],14,-187363961),i,m,d[n+8],20,1163531501),r=md5_gg(r,i=md5_gg(i,m=md5_gg(m,f,r,i,d[n+13],5,-1444681467),f,r,d[n+2],9,-51403784),m,f,d[n+7],14,1735328473),i,m,d[n+12],20,-1926607734),r=md5_hh(r,i=md5_hh(i,m=md5_hh(m,f,r,i,d[n+5],4,-378558),f,r,d[n+8],11,-2022574463),m,f,d[n+11],16,1839030562),i,m,d[n+14],23,-35309556),r=md5_hh(r,i=md5_hh(i,m=md5_hh(m,f,r,i,d[n+1],4,-1530992060),f,r,d[n+4],11,1272893353),m,f,d[n+7],16,-155497632),i,m,d[n+10],23,-1094730640),r=md5_hh(r,i=md5_hh(i,m=md5_hh(m,f,r,i,d[n+13],4,681279174),f,r,d[n+0],11,-358537222),m,f,d[n+3],16,-722521979),i,m,d[n+6],23,76029189),r=md5_hh(r,i=md5_hh(i,m=md5_hh(m,f,r,i,d[n+9],4,-640364487),f,r,d[n+12],11,-421815835),m,f,d[n+15],16,530742520),i,m,d[n+2],23,-995338651),r=md5_ii(r,i=md5_ii(i,m=md5_ii(m,f,r,i,d[n+0],6,-198630844),f,r,d[n+7],10,1126891415),m,f,d[n+14],15,-1416354905),i,m,d[n+5],21,-57434055),r=md5_ii(r,i=md5_ii(i,m=md5_ii(m,f,r,i,d[n+12],6,1700485571),f,r,d[n+3],10,-1894986606),m,f,d[n+10],15,-1051523),i,m,d[n+1],21,-2054922799),r=md5_ii(r,i=md5_ii(i,m=md5_ii(m,f,r,i,d[n+8],6,1873313359),f,r,d[n+15],10,-30611744),m,f,d[n+6],15,-1560198380),i,m,d[n+13],21,1309151649),r=md5_ii(r,i=md5_ii(i,m=md5_ii(m,f,r,i,d[n+4],6,-145523070),f,r,d[n+11],10,-1120210379),m,f,d[n+2],15,718787259),i,m,d[n+9],21,-343485551),m=safe_add(m,h),f=safe_add(f,t),r=safe_add(r,g),i=safe_add(i,e)}return Array(m,f,r,i)}function md5_cmn(d,_,m,f,r,i){return safe_add(bit_rol(safe_add(safe_add(_,d),safe_add(f,i)),r),m)}function md5_ff(d,_,m,f,r,i,n){return md5_cmn(_&m|~_&f,d,_,r,i,n)}function md5_gg(d,_,m,f,r,i,n){return md5_cmn(_&f|m&~f,d,_,r,i,n)}function md5_hh(d,_,m,f,r,i,n){return md5_cmn(_^m^f,d,_,r,i,n)}function md5_ii(d,_,m,f,r,i,n){return md5_cmn(m^(_|~f),d,_,r,i,n)}function safe_add(d,_){var m=(65535&d)+(65535&_);return(d>>16)+(_>>16)+(m>>16)<<16|65535&m}function bit_rol(d,_){return d<<_|d>>>32-_}
  
  // Здесь вы можете получить хеш-код своего числа с картинки, если захотите добавить новые изображения или заменить текущие
  // alert(MD5("82815df78713202f8a6f26dec059b920" + "Код с картинки"));
  
  // Создаем массив с хеш-кодами чисел из капчи (20 элементов)

  var arrCode = [
    "ac6374f590a51824b81faf3c72c6c788",
    "8e4aa172f6ded25620460d4a824b586b",
    "2f4adaadd97c056a6a9cfbeda8c32b7e",
    "9d82fff20d147e6093fa5040e24d057a",
    "360ca850e2343fe23faed6da9420c637",
    "e6bafc4e2eb9f6787fcee22d95def7d7",
    "9f49d1881813e54574bbd1aa31a30ebd",
    "c26c71af20d60dbbc842b2a514788c74",
    "edb66a1ef2c5549c7cb80f4945a11f9c",
    "ca0580d3567099e07367ba6b79302c6b",
    "4e9054c66c467968b3fafefd91f76279",
    "ca9909e731055d40298c12535288f09b",
    "26d54bf3c264a351277832c5036a3127",
    "ef352e0c1de73fe3c48c19f93e5772f0",
    "22419c292a0ffa5a0fb08f596d091937",
    "4b550f2257ab7e0c778de479a1ce48ea",
    "a0aa1f9d7e92e736a9f2a58e337c97ea",
    "c3b094f65e82449dca46be59a01a00c3",
    "398d2eb15af2a10894fb8a1bcff084d8",
    "3e6c3fdafd36a6aa6f7dd5117ac33a65"
  ];
  
  // Объявляем переменную для дальнейшего присвоения ей случайного ключа массива
  var randKey;
  
  // Запускаем обход кнопок "Отправить" для каждой формы (в моем случае их было 3 на странице). Укажите свой класс формы и кнопки
  // Если у вас тоже несколько форм, и они имеют разные классы - укажите их через запятую. Пример: jQuery(".anketa-1 .send-1, .anketa-2 .send-2")
  jQuery("#webform-client-form-141 .form-actions input[type=submit]").each(function(){
    // Генерируем случайный ключ массива и заносим значение в переменную
    randKey = Math.floor(Math.random() * arrCode.length);
    // Добавляем блок с капчей перед кнопкой "Отправить". Т.к. имена изображений имеют числовые значения, мы подставляем в имя картинки случайное число (от 0 до 19)
    // Это же число мы вносим в атрибут alt тега input, чтобы потом легко забрать его и получить соответствующее значение из массива arrCode
    // В этой строчке мы также указываем путь до изображений, измените его, если требуется
    jQuery(this).before('<div class="captcha"><img src="/captcha_img/'+ randKey +'.jpg"><input type="text" placeholder="Код с картинки" alt="'+ randKey +'"></div>');
  });
  // Вешаем проверку капчи, которая будет производиться в момент отправки формы
  // Если у вас несколько форм, и они имеют разные классы - укажите их через запятую. Пример: jQuery(".anketa-1, .anketa-2")
  jQuery("#webform-client-form-141").submit(function(){
    // Получаем объект поля для ввода капчи
    var input = jQuery(this).find(".captcha input");
    // Получаем введенные в него данные и удаляем пробелы по краям
    var inputVal = input.val().trim();
    // Получаем ключ массива из атрибута alt
    var inputAlt = input.attr("alt");
    // Пристыковываем хеш-код к значению, которое ввел пользователь и хешируем эту строку по MD5
    var inputCode = MD5("82815df78713202f8a6f26dec059b920" + inputVal);
    // Получаем объект блока капчи
    var captcha = jQuery(this).find(".captcha");
    // Удаляем блок с ошибкой, если он остался от предыдущих неудачных попыток
    captcha.find("div").remove();
    // Проверяем переменную на существование, в нашем случае - на пустоту
    if(!inputVal){
      // Если переменная пустая, вставляем блок с текстом об ошибке
      captcha.prepend("<div class='titles'>Вы не ввели код с картинки</div>");
      // Запрещаем отправку формы
      return false;
    }
    // Проверяем соответствие хеша введенной капчи с хешем из массива, полученным по ключу
    else if(inputCode != arrCode[inputAlt]){
      // Если хеш-коды не идентичны, вставляем блок с текстом об ошибке
      captcha.prepend("<div>Код с картинки введен неверно</div>");
      // Запрещаем отправку формы
      return false;
    }
    // Это условие будет выполняться в случае успешного введения капчи
    else{
      //document.querySelector('#application-modal').classList.remove('opened');
      //document.querySelector('#application-modal-success').classList.add('opened');
    }
  });
});
*/


      