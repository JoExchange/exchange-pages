/* Noosaville Thrift Trail: live map, route and opening hours.
   Carried over from the GHL custom code block (Jo, 14 Dec 2026), restyled for the new site.
   Settings come from data attributes on #oss-trail (filled in by build.py on the live build):
     data-maps-key  Google Maps key (restricted to the website)
     data-hours-url "Op Shop Trail" Google Sheet web app (live hours, refreshed daily)
   Without them the page keeps the saved hours below and the plain shop list. */
(function(){
  var root = document.getElementById("oss-trail");
  if (!root) return;
  var MAPS_KEY  = root.getAttribute("data-maps-key") || "";
  var HOURS_URL = root.getAttribute("data-hours-url") || "";

  // Backup copy, shown if the Sheet can't be reached. Hours captured 6 Dec 2026. Week = Sun..Sat.
  var SHOPS = [
    {id:"ChIJmzkKj6tpk2sRl8BytHwN7vc", name:"The Fashion Exchange", about:"Curated pre-loved fashion and consignment store", addr:"Lower Level, 29 Rene St, Noosaville", lat:-26.4152587, lng:153.0427663, home:true,
      week:[[["1000","1600"]],[],[["0900","1600"]],[["0900","1600"]],[["0900","1600"]],[["0900","2000"]],[["0900","1800"]]]},
    {id:"ChIJz9ex-sdok2sRbpCfI1BediU", name:"The Hub Food Outlet & Op Shop", about:"Discount food outlet and op shop at Noosa Church", addr:"Noosa Church, 202 Eumundi Noosa Rd, Noosaville", lat:-26.4110163, lng:153.038985,
      week:[[],[],[["0830","1430"]],[["0830","1430"]],[["0830","1430"]],[["0830","1430"]],[["0830","1200"]]]},
    {id:"ChIJFQ1zwTxpk2sRD-tjSpUuE3Y", name:"El Badi Noosa", about:"Furniture, homewares and clothing", addr:"Unit 1, 17 Rene St, Noosaville", lat:-26.4140613, lng:153.0429768,
      week:[[["1000","1500"]],[["0900","1630"]],[["0900","1630"]],[["0900","1630"]],[["0900","1630"]],[["0900","1630"]],[["0900","1500"]]]},
    {id:"ChIJI2u_NHlpk2sRpFBs-QYqYOw", name:"Thrifter Noosa", about:"Pre-loved clothing store", addr:"4 Action St, Noosaville", lat:-26.4146141, lng:153.0435034,
      week:[[["1000","1400"]],[["0900","1400"]],[["0900","1400"]],[["0900","1400"]],[["0900","1400"]],[["0900","1400"]],[["1000","1400"]]]},
    {id:"ChIJgcVPcclok2sR-FlOhCY2fbA", name:"Waves of Kindness", about:"Charity op shop: books, clothing, furniture and homewares", addr:"25 Production St, Noosaville", lat:-26.4180591, lng:153.0453664,
      week:[[["0900","1500"]],[["0830","1630"]],[["0830","1630"]],[["0830","1630"]],[["0830","1630"]],[["0830","1630"]],[["0830","1500"]]]},
    {id:"ChIJ62Q9aMNok2sRfzv8L88JlKI", name:"Vinnies Noosaville", about:"St Vincent de Paul charity op shop", addr:"4 Eenie Creek Rd, Noosaville", lat:-26.4120952, lng:153.0444602,
      week:[[["1000","1400"]],[["0900","1600"]],[["0900","1600"]],[["0900","1600"]],[["0900","1600"]],[["0900","1600"]],[["0900","1600"]]]},
    {id:"ChIJL1HqgsVok2sRbP8_F8FBQUM", name:"Salvos Family Store", about:"Salvation Army op shop", addr:"20 Eenie Creek Rd, Noosaville", lat:-26.4121487, lng:153.0464602,
      week:[[],[["0900","1600"]],[["0900","1600"]],[["0900","1600"]],[["0900","1600"]],[["0900","1600"]],[["0900","1300"]]]},
    {id:"ChIJcUoBmNVpk2sRhRG3MZcQ8ZU", name:"Making Lives Matter", about:"Charity op shop: clothing and homewares", addr:"4 Venture Dr, Noosaville", lat:-26.4083299, lng:153.0466032,
      week:[[["1000","1500"]],[["0900","1600"]],[["0900","1600"]],[["0900","1600"]],[["0900","1600"]],[["0900","1600"]],[["0900","1500"]]]},
    {id:"ChIJZ8GtEB5pk2sRmzyrKU0SmqM", name:"Salvos Homemaker Store", about:"Salvation Army op shop: furniture and homewares", addr:"4/18 Thomas St, Noosaville", lat:-26.4011735, lng:153.0626302,
      week:[[["1000","1500"]],[["0900","1630"]],[["0900","1630"]],[["0900","1630"]],[["0900","1630"]],[["0900","1630"]],[["0900","1600"]]]},
    {id:"ChIJ8zIBJ3Jpk2sRhlU-cfJkov4", name:"Lifeline Noosaville", about:"Lifeline charity op shop: clothing, homewares and books", addr:"2/5 Gibson Rd, Noosaville", lat:-26.4016561, lng:153.0661346,
      week:[[["1000","1500"]],[["0900","1630"]],[["0900","1630"]],[["0900","1630"]],[["0900","1630"]],[["0900","1630"]],[["0900","1600"]]]},
    {id:"ChIJTZM_ojtpk2sRELMXdz87iTc", name:"RSPCA Op Shop", about:"RSPCA charity op shop: clothing, books, furniture and homewares", addr:"1/5 Gibson Rd, Noosaville", lat:-26.401615, lng:153.0661481,
      week:[[["0900","1630"]],[["0900","1630"]],[["0900","1630"]],[["0900","1630"]],[["0900","1630"]],[["0900","1630"]],[["0900","1630"]]]}
  ];

  var PINK = "#D357A1", INK = "#231F20", BLUE = "#046285";
  window.dataLayer = window.dataLayer || [];
  if (typeof window.gtag !== "function"){ window.gtag = function(){ window.dataLayer.push(arguments); }; }
  function track(name, params){ try { window.gtag("event", name, params || {}); } catch(e){} }

  var DAYS = ["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"];
  var listEl = document.getElementById("oss-list");
  var footEl = document.getElementById("oss-foot");
  var summaryEl = document.getElementById("oss-summary");
  root.classList.add("oss-on");

  // Noosa is UTC+10 all year (no daylight saving)
  function noosaNow(){
    var d = new Date(Date.now() + 10*3600*1000);
    return {day:d.getUTCDay(), hhmm:("0"+d.getUTCHours()).slice(-2) + ("0"+d.getUTCMinutes()).slice(-2)};
  }
  function fmt(t){
    var h = parseInt(t.slice(0,2),10), m = t.slice(2);
    if (h === 24) return "midnight";
    var ap = h >= 12 ? "pm" : "am", h12 = h % 12 || 12;
    return h12 + (m === "00" ? "" : ":" + m) + ap;
  }
  function dayText(r){
    if (!r || !r.length) return "Closed";
    return r.map(function(x){ return (x[0]==="0000" && x[1]==="2400") ? "Open 24 hours" : fmt(x[0]) + "–" + fmt(x[1]); }).join(", ");
  }
  function status(s){
    if (s.status && s.status !== "OPERATIONAL") return {open:false, label: s.status === "CLOSED_TEMPORARILY" ? "Temporarily closed" : "Closed"};
    var n = noosaNow(), t = s.week[n.day] || [];
    for (var i=0;i<t.length;i++) if (n.hhmm >= t[i][0] && n.hhmm < t[i][1]) return {open:true, label:"Open now, until " + fmt(t[i][1])};
    for (var j=0;j<t.length;j++) if (n.hhmm < t[j][0]) return {open:false, label:"Closed, opens " + fmt(t[j][0])};
    return {open:false, label:"Closed now"};
  }
  function esc(s){ return String(s).replace(/[&<>"]/g, function(c){ return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]; }); }

  var dayFilter = "today";
  function chosenDay(){ return dayFilter === "today" ? noosaNow().day : parseInt(dayFilter,10); }
  function visibleShops(){
    var d = chosenDay();
    return SHOPS.filter(function(s){
      if (s.home) return true;
      if (s.status && s.status !== "OPERATIONAL") return false;
      return (s.week[d] || []).length > 0;
    });
  }

  function render(){
    var today = chosenDay(), isToday = dayFilter === "today", shown = visibleShops();
    if (shown.length < 2){
      listEl.innerHTML = '<li class="oss-empty">None of the other shops are open on ' + DAYS[today] + '. Try another day.</li>';
      updateMarkers(); return;
    }
    var listShops = isToday ? SHOPS : shown;
    listEl.innerHTML = listShops.map(function(s){
      var stop = shown.indexOf(s), off = stop === -1;
      var st = off ? {open:false, label:(s.status && s.status !== "OPERATIONAL") ? status(s).label : "Closed today"}
        : isToday ? status(s) : {open:true, label:"Open " + DAYS[today]};
      var rows = [1,2,3,4,5,6,0].map(function(d){
        return '<tr' + (d === today ? ' class="is-today"' : '') + '><td>' + DAYS[d] + '</td><td>' + dayText(s.week[d]) + '</td></tr>';
      }).join("");
      var link = s.mapsUrl || ("https://www.google.com/maps/place/?q=place_id:" + s.id);
      return '<li' + (off ? ' class="off"' : '') + ' data-n="' + (off ? '' : stop + 1) + '">' +
        '<b>' + esc(s.name) + '</b>' +
        (s.about ? '<span>' + esc(s.about) + '</span>' : '') +
        '<span class="addr">' + esc(s.addr) + '</span>' +
        '<span class="oss-badge ' + (st.open ? 'open' : 'closed') + '">' + st.label + '</span>' +
        '<span class="oss-today">' + (isToday ? 'Today' : DAYS[today]) + ': ' + dayText(s.week[today]) + '</span>' +
        '<details><summary>All hours</summary><table>' + rows + '</table></details>' +
        '<a href="' + link + '" target="_blank" rel="noopener" data-shop="' + esc(s.name) + '">Open in Google Maps</a></li>';
    }).join("");
    updateMarkers();
  }

  function loadHours(){
    if (!HOURS_URL){ footEl.textContent = "Saved hours from 6 December 2026. Check each shop's Google listing before you go."; return; }
    fetch(HOURS_URL).then(function(r){ return r.json(); }).then(function(data){
      var live = (data.shops || []).filter(function(p){ return p && p.id && typeof p.lat === "number" && typeof p.lng === "number"; });
      if (live.length){
        var old = {}; SHOPS.forEach(function(s){ old[s.id] = s; });
        SHOPS = live.map(function(p, i){
          var prev = old[p.id] || {};
          return {id:p.id, name:p.name || prev.name || "", addr:p.addr || prev.addr || "", about:p.about || prev.about || "",
            lat:p.lat, lng:p.lng, home:i === 0,
            week:(p.week && p.week.length === 7) ? p.week : (prev.week || [[],[],[],[],[],[],[]]),
            status:p.status, mapsUrl:p.mapsUrl};
        });
        buildMarkers();
      }
      render(); drawRoute();
      if (data.updated){
        var d = new Date(data.updated);
        footEl.textContent = "Hours from each shop's Google listing, last checked " + d.toLocaleDateString("en-AU", {day:"numeric", month:"short", year:"numeric", timeZone:"Australia/Brisbane"}) + ".";
      }
    }).catch(function(){ footEl.textContent = "Showing saved hours. Check each shop's Google listing before you go."; });
  }

  // Map and route (Google Routes API)
  var mode = "DRIVING", map, markers = {}, info, lines = [], routeRun = 0;
  function updateMarkers(){
    if (!map) return;
    var shown = visibleShops(); if (shown.length < 2) shown = [];
    SHOPS.forEach(function(s){
      var i = shown.indexOf(s), mk = markers[s.id]; if (!mk) return;
      if (i === -1){ mk.setMap(null); return; }
      mk.setLabel({text:String(i+1), color:"#ffffff", fontWeight:"700"});
      if (!mk.getMap()) mk.setMap(map);
    });
  }
  function clearLines(){ routeRun++; lines.forEach(function(l){ l.setMap(null); }); lines = []; }
  function ll(s){ return {location:{latLng:{latitude:s.lat, longitude:s.lng}}}; }
  function secs(d){ return parseInt(String(d || "0").replace("s",""),10) || 0; }
  function routes(body){
    return fetch("https://routes.googleapis.com/directions/v2:computeRoutes", {
      method:"POST",
      headers:{"Content-Type":"application/json", "X-Goog-Api-Key":MAPS_KEY,
        "X-Goog-FieldMask":"routes.duration,routes.distanceMeters,routes.polyline.encodedPolyline,routes.legs.steps.travelMode"},
      body:JSON.stringify(body)
    }).then(function(r){ return r.json(); }).then(function(j){ return (j.routes && j.routes[0]) || null; });
  }
  function drawLine(route, colour, dashed){
    var path = google.maps.geometry.encoding.decodePath(route.polyline.encodedPolyline);
    var o = {path:path, map:map, strokeColor:colour, strokeOpacity:dashed ? 0 : .9, strokeWeight:5};
    if (dashed) o.icons = [{icon:{path:"M 0,-1 0,1", strokeOpacity:1, strokeColor:colour, scale:3}, offset:"0", repeat:"12px"}];
    lines.push(new google.maps.Polyline(o));
  }
  function drawRoute(){
    if (!window.google || !map) return;
    clearLines();
    var run = routeRun, shown = visibleShops();
    if (shown.length < 2){ summaryEl.textContent = ""; return; }
    if (mode === "TRANSIT"){ drawBusRoute(shown, run); return; }
    summaryEl.textContent = "Planning route…";
    routes({origin:ll(shown[0]), destination:ll(shown[shown.length-1]), intermediates:shown.slice(1,-1).map(ll),
      travelMode: mode === "WALKING" ? "WALK" : "DRIVE"})
    .then(function(r){
      if (run !== routeRun) return;
      if (!r){ summaryEl.textContent = ""; return; }
      drawLine(r, PINK);
      summaryEl.textContent = (r.distanceMeters/1000).toFixed(1) + " km, about " + Math.round(secs(r.duration)/60) +
        " min " + (mode === "WALKING" ? "walking" : "driving") + ", plus browsing time";
    }).catch(function(){ if (run === routeRun) summaryEl.textContent = ""; });
  }
  function busDeparture(){
    if (dayFilter === "today") return new Date(Date.now() + 60*1000);
    var n = noosaNow(), target = parseInt(dayFilter,10), add = (target - n.day + 7) % 7; if (add === 0) add = 7;
    var d = new Date(Date.now() + 10*3600*1000);
    d.setUTCDate(d.getUTCDate() + add); d.setUTCHours(9,30,0,0);
    return new Date(d.getTime() - 10*3600*1000);
  }
  function drawBusRoute(shown, run){
    summaryEl.textContent = "Planning bus route…";
    var when = busDeparture().toISOString(), total = 0, bus = 0, walk = 0, jobs = [];
    for (var i = 0; i < shown.length - 1; i++){
      (function(a, b){
        jobs.push(routes({origin:ll(a), destination:ll(b), travelMode:"TRANSIT", departureTime:when, transitPreferences:{allowedTravelModes:["BUS"]}})
        .then(function(r){
          var usesBus = r && r.legs && r.legs.some(function(l){ return (l.steps || []).some(function(st){ return st.travelMode === "TRANSIT"; }); });
          if (usesBus) return {r:r, bus:true};
          return routes({origin:ll(a), destination:ll(b), travelMode:"WALK"}).then(function(w){ return {r:w, bus:false}; });
        }).catch(function(){ return null; }));
      })(shown[i], shown[i+1]);
    }
    Promise.all(jobs).then(function(res){
      if (run !== routeRun) return;
      res.forEach(function(x){
        if (!x || !x.r) return;
        drawLine(x.r, x.bus ? BLUE : PINK, !x.bus);
        total += secs(x.r.duration); if (x.bus) bus++; else walk++;
      });
      summaryEl.textContent = "About " + Math.round(total/60) + " min travel, " +
        (bus ? bus + " bus leg" + (bus > 1 ? "s" : "") + " (blue), " : "no buses needed, ") +
        walk + " walk" + (walk !== 1 ? "s" : "") + " between nearby shops";
    });
  }
  function buildMarkers(){
    if (!map) return;
    Object.keys(markers).forEach(function(k){ markers[k].setMap(null); });
    markers = {};
    if (!info) info = new google.maps.InfoWindow();
    var bounds = new google.maps.LatLngBounds();
    SHOPS.forEach(function(s, i){
      var mk = new google.maps.Marker({position:{lat:s.lat, lng:s.lng}, map:map, title:s.name,
        label:{text:String(i+1), color:"#ffffff", fontWeight:"700"},
        icon:{path:google.maps.SymbolPath.CIRCLE, scale:13, fillColor:s.home ? PINK : INK, fillOpacity:1, strokeColor:"#ffffff", strokeWeight:2}});
      mk.addListener("click", function(){ info.setContent("<strong>" + esc(s.name) + "</strong><br>" + status(s).label); info.open(map, mk); });
      markers[s.id] = mk; bounds.extend(mk.getPosition());
    });
    map.fitBounds(bounds);
    updateMarkers();
  }
  window.ossInitMap = function(){
    var el = document.getElementById("oss-map");
    el.textContent = "";
    map = new google.maps.Map(el, {center:{lat:-26.410, lng:153.050}, zoom:14, mapTypeControl:false, streetViewControl:false});
    buildMarkers(); drawRoute();
  };

  Array.prototype.forEach.call(root.querySelectorAll(".oss-btn"), function(b){
    b.addEventListener("click", function(){
      mode = b.getAttribute("data-mode");
      track("trail_travel_mode", {mode: mode === "WALKING" ? "Walking" : mode === "TRANSIT" ? "Bus" : "Driving"});
      Array.prototype.forEach.call(root.querySelectorAll(".oss-btn"), function(x){ x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      drawRoute();
    });
  });
  document.getElementById("oss-day").addEventListener("change", function(e){
    dayFilter = e.target.value; render(); drawRoute();
    track("trail_day_selected", {day: dayFilter === "today" ? "Today" : DAYS[parseInt(dayFilter,10)]});
  });
  listEl.addEventListener("click", function(e){
    var a = e.target.closest && e.target.closest("a[data-shop]");
    if (a) track("trail_shop_map_click", {shop_name: a.getAttribute("data-shop")});
  });

  render();
  loadHours();
  setInterval(render, 60*1000);
  if (MAPS_KEY){
    var sc = document.createElement("script");
    sc.src = "https://maps.googleapis.com/maps/api/js?key=" + encodeURIComponent(MAPS_KEY) + "&libraries=geometry&callback=ossInitMap&loading=async";
    sc.async = true;
    document.head.appendChild(sc);
  } else {
    document.getElementById("oss-map").textContent = "The route map shows on the live site.";
  }
})();
