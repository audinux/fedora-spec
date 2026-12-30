# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Valvette.webp

Name: fm1-Valvette
Version: 0.2.1
Release: 1.beta%{?dist}
Summary: A singing tube keyboard, inspired by the Ondioline: press into a note to swell it, flick the encoder to wobble the sprung key, and stack up to six tone tabs (flute, oboe, voices, trumpet...). Six models, 24 presets, quarter tones, and a little band in six styles that plays a tune for every…
License: GPL-3.0
URL: https://github.com/sfrey/valvette
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/valvette-0.2.1-beta.fwsc

%description
A singing tube keyboard, inspired by the Ondioline: press into a note to swell it, flick the encoder to wobble the sprung key, and stack up to six tone tabs (flute, oboe, voices, trumpet...). Six models, 24 presets, quarter tones, and a little band in six styles that plays a tune for every…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.1-1.beta
- update to Wed Dec 30 2026-1