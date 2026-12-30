# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-GIO-1.webp

Name: fm1-GIO-1
Version: 0.3.3
Release: 1.beta%{?dist}
Summary: A generative disco machine after Giorgio Moroder's Munich sound. It plays itself: a sequenced bass, strings or choir, a lead that answers what you play on the white keys, four-on-the-floor drums. Nine songs, each a form with its own chords. Pick a song, key and bass pattern; hold or skip sections.
License: MPL-2.0
URL: https://github.com/GuinanNo1/fm1-gio
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/gio-0.3.3-beta.fwsc

%description
A generative disco machine after Giorgio Moroder's Munich sound. It plays itself: a sequenced bass, strings or choir, a lead that answers what you play on the white keys, four-on-the-floor drums. Nine songs, each a form with its own chords. Pick a song, key and bass pattern; hold or skip sections.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.3.3-1.beta
- update to Wed Dec 30 2026-1