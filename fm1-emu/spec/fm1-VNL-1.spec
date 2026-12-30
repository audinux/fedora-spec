# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-VNL-1.webp

Name: fm1-VNL-1
Version: 0.9.2
Release: 1%{?dist}
Summary: A generative lo-fi DJ groovebox: endless, complete songs built with music theory, each with its own key, chords, layout and six-part band (drums, bass, accompaniment, lead, pad, texture). Let it play, or shape the songs live.
License: GPL-3.0
URL: https://github.com/pianomansam/fm1-vnl
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/vnl1-0.9.2.fwsc

%description
A generative lo-fi DJ groovebox: endless, complete songs built with music theory, each with its own key, chords, layout and six-part band (drums, bass, accompaniment, lead, pad, texture). Let it play, or shape the songs live.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.2-1
- update to Wed Dec 30 2026-1